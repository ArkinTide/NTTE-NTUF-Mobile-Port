function scrHandleVolumeControl(type, val) {
    if type == "volumeButtonPressed" {
        if val == "down" {
            with ButtonActive {
                if volume_control_command == 0 volume_control_command = 1
            }
        } else {
            with ButtonSwap {
                if volume_control_command == 0 volume_control_command = 1
            }
        }
    }
    // Handle release and "unhold"
    else if type == "volumeButtonReleased" {
        if val == "down" {
            with ButtonActive {
                if volume_control_command != 0 volume_control_command = -1
            }
        } else {
            with ButtonSwap {
                if volume_control_command != 0 volume_control_command = -1
            }
        }
    }
}
// UberCont owns the queue. The player may spawn after Room Start or Continue.
function scrNTTEVolumeSync(_reset=false) {
    if (os_type!=os_android || volqueue==-1) return;
    var _capture=!_reset && opt_volumecontrol && !paused && !opt_keyboard && !opt_gamepad
        && instance_exists(Player) && !instance_exists(MenuOptions);
    if (!_reset && _capture==volume_capture) return;
    volume_capture=_capture;
    SetVolumeControl(_capture);
    ds_queue_clear(volqueue);
    with (ButtonActive) volume_control_command=0;
    with (ButtonSwap) volume_control_command=0;
}
