if(scrNTTEUpdateSocialEvent(async_load)) exit

if !volume_capture || volqueue == -1 || paused || opt_gamepad || opt_keyboard exit
var _type=async_load[? "type"], _key=async_load[? "volume"]
if (_type!="volumeButtonPressed" && _type!="volumeButtonReleased") || (_key!="up" && _key!="down") exit

ds_queue_enqueue(volqueue, [_type,_key])