import pytest
from PySide6.QtWidgets import QApplication
from ui.dialogs.select_master_dialog import SelectMasterDialog


@pytest.fixture(scope="module")
def qapp():
    app = QApplication.instance()
    if not app:
        app = QApplication([])
    yield app


def test_select_master_dialog_has_two_tabs_and_full_features(qapp):
    """Kiểm tra SelectMasterDialog có đủ 2 tab, đồng bộ 2 chiều giọng đọc và đầy đủ các tính năng giống SingleVoiceSetupDialog."""
    dlg = SelectMasterDialog(
        workspace_root="",
        video_path="",
        blur_rect=(0.12, 0.78, 0.76, 0.09),
    )

    # 1. Kiểm tra 2 tab rộng rãi
    assert dlg.main_tabs.count() == 2

    # 2. Kiểm tra đồng bộ giọng 2 chiều giữa Tab 1 (quick) và Tab 2 (main)
    if dlg.combo_male_voice.count() > 1:
        dlg.combo_male_voice_quick.setCurrentIndex(1)
        assert dlg.combo_male_voice.currentIndex() == 1
        dlg.combo_male_voice.setCurrentIndex(0)
        assert dlg.combo_male_voice_quick.currentIndex() == 0

    if dlg.combo_female_voice.count() > 1:
        dlg.combo_female_voice_quick.setCurrentIndex(1)
        assert dlg.combo_female_voice.currentIndex() == 1

    # 3. Kiểm tra Mục 3: Che chữ Trung & Phụ đề Tiếng Việt
    assert dlg.is_blur_mask_enabled() is True
    assert dlg.get_mask_mode() == "blur"
    assert dlg.get_blur_rect() == (0.12, 0.78, 0.76, 0.09)
    assert dlg.is_burn_subtitles_enabled() is True

    dlg.chk_blur_mask.setChecked(False)
    assert dlg.is_blur_mask_enabled() is False
    assert dlg.get_mask_mode() == "none"
    assert dlg.get_blur_rect() is None

    dlg.chk_blur_mask.setChecked(True)
    idx_box = dlg.combo_mask_mode.findData("box")
    assert idx_box >= 0
    dlg.combo_mask_mode.setCurrentIndex(idx_box)
    assert dlg.get_mask_mode() == "box"

    sub_cfg = dlg.get_subtitle_config()
    assert sub_cfg.mask_mode == "box"
    assert sub_cfg.dynamic_mask is True
    assert sub_cfg.blur_rect == (0.12, 0.78, 0.76, 0.09)

    # 4. Kiểm tra Mục 6: Delogo AI đầy đủ trường
    dlg.chk_delogo_bilibili.setChecked(True)
    dlg.chk_delogo_watermark.setChecked(True)
    dlg.chk_delogo_custom.setChecked(True)
    dlg.spin_delogo_x.setValue(10.0)
    dlg.spin_delogo_y.setValue(5.0)
    dlg.spin_delogo_w.setValue(25.0)
    dlg.spin_delogo_h.setValue(12.0)

    delogo = dlg.get_delogo_settings()
    assert delogo["delogo_bilibili"] is True
    assert delogo["delogo_watermark"] is True
    assert delogo["delogo_watermark_rect"] is not None
    assert delogo["delogo_custom"] is True
    assert delogo["delogo_custom_rect"] == (0.1, 0.05, 0.25, 0.12)
