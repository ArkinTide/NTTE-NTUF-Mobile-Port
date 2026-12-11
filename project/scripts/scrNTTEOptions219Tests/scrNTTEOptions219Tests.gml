function scrNTTEOptions219Tests() {
    var _before = scrNTTEFullInstances(all), _seed = random_get_seed();
    var _saved_move = UberCont.saveData[? "controls_ntte_optimized_movement"];
    var _saved_blood = UberCont.saveData[? "visual_ntte_blood"];
    var _saved_area = GameCont.area;
    var _canvas = noone;
    try {
        ds_map_delete(UberCont.saveData, "controls_ntte_optimized_movement");
        ds_map_delete(UberCont.saveData, "visual_ntte_blood");
        scrOptionsUpdate();
        assert(UberCont.opt_ntte_optimized_movement && !UberCont.opt_ntte_blood, "Wrong defaults for older saves");
        var _menu = instance_create(0, 0, MenuOptions);
        var _move = false, _blood = false;
        with (_menu) {
            scrOptionsMenuChangeCategory(OptionCategory.Controls);
            for (var _i = 0; _i < array_length(items); ++_i)
                if ((items[_i][$ "key"] ?? "") == "controls_ntte_optimized_movement")
                    _move = items[_i].value;
            scrOptionsMenuChangeCategory(OptionCategory.Video);
            for (var _i = 0; _i < array_length(items); ++_i)
                if ((items[_i][$ "key"] ?? "") == "visual_ntte_blood")
                    _blood = !items[_i].value;
        }
        assert(_move && _blood, "The options were missing from their requested menus");
        instance_destroy(_menu, false);
        save_set_value("controls", "ntte_optimized_movement", false);
        save_set_value("visual", "ntte_blood", true);
        scrOptionsUpdate();
        assert(!UberCont.opt_ntte_optimized_movement && UberCont.opt_ntte_blood, "The switches did not restore saved values");

        var _actor = instance_create(10056, 10016, Bandit);
        var _hp = _actor.hp;
        var _hit = scr_hit(_actor, 1, HitId.None, false, 0, 2);
        assert(_hit && _actor.hp == _hp - 1, "Blood integration altered normal hit damage");
        _canvas = instance_find(NTTEBloodEffects, 0);
        assert(instance_exists(_canvas) && array_length(_canvas.blood_particles) == 4, "Accepted hit did not emit one streak and three flecks");
        var _crystal = instance_create(10088, 10016, LaserCrystal);
        var _ignored = scrNTTEBloodBeforeHit(_crystal, 1);
        assert(is_undefined(_ignored), "Crystal should be excluded by the original mod");
        with (_canvas) {
            repeat (40) scrNTTEBloodStamp(10016, 10016, c_red);
            assert(array_length(blood_cells[$ "78/78"].stamps) == 32, "Ground cell exceeded its render budget");
            repeat (160) scrNTTEBloodParticle(10016, 10016, sprNTTEBloodGore, c_red, 0, 1, 1);
            assert(array_length(blood_particles) == 128, "Airborne effect budget leaked");
            assert(sprite_get_number(sprNTTEBloodGore) == 7 && sprite_get_number(sprNTTEBloodSplat) == 6
                && sprite_get_number(sprNTTEBloodStreak) == 7 && sprite_get_number(sprNTTEBloodDamage) == 4,
                "Imported strips lost sprite frames");
            var _control = random_get_seed();
            repeat (20) scrNTTEBloodRandom();
            assert(random_get_seed() == _control, "Cosmetic RNG changed the game RNG seed");
            scrNTTEBloodDraw();
        }
        GameCont.area = 101;
        with (_canvas) scrNTTEBloodStep();
        assert(!instance_exists(_canvas), "Transition area retained the old room's effects");
        GameCont.area = _saved_area;
        _canvas = scrNTTEBloodCanvas();
        save_set_value("visual", "ntte_blood", false);
        scrOptionsUpdate();
        with (_canvas) scrNTTEBloodStep();
        assert(!instance_exists(_canvas) && is_undefined(scrNTTEBloodBeforeHit(_actor, 1)), "Disabling Blood Effects left simulation active");
        scrNTTESmokeLog("PASS 219 settings defaults, options categories, saved values, actual hit, original artwork, bounded effects and scene reset");
    } finally {
        GameCont.area = _saved_area;
        scrNTTEFullMergedRuntimeTestCleanup(_before);
        if (is_undefined(_saved_move)) ds_map_delete(UberCont.saveData, "controls_ntte_optimized_movement");
        else UberCont.saveData[? "controls_ntte_optimized_movement"] = _saved_move;
        if (is_undefined(_saved_blood)) ds_map_delete(UberCont.saveData, "visual_ntte_blood");
        else UberCont.saveData[? "visual_ntte_blood"] = _saved_blood;
        scrOptionsUpdate();
        random_set_seed(_seed);
    }
}
