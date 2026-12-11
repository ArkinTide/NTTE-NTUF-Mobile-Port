event_inherited()

if instance_exists(MenuOptions) or UberCont.opt_keyboard or UberCont.opt_gamepad
	exit

// Precise touch movement with captured ownership and stable analog speed.
if (UberCont.opt_ntte_optimized_movement) scrFRMovementStick214();
else scrFRMovementStickOriginal219();
