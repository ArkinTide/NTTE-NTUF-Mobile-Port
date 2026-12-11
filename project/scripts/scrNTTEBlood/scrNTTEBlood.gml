// Native visual port of blood.mod.gml. Original by Yokin, edits by YAL and Blaac.
// Keep cosmetic randomness independent from combat and level generation.
function scrNTTEBloodRandom() {
    blood_seed = (blood_seed * 1664525 + 1013904223) mod 4294967296;
    return blood_seed / 4294967296;
}

function scrNTTEBloodCanvas() {
    var _id = instance_find(NTTEBloodEffects, 0);
    if (!instance_exists(_id)) _id = instance_create_depth(0, 0, 7, NTTEBloodEffects);
    return _id;
}

function scrNTTEBloodAllowed() {
    return UberCont.opt_ntte_blood && instance_exists(GameCont) && !instance_exists(GenCont)
        && GameCont.area != 101 && (!instance_exists(TopCont) || !scrNTTEFullValue(TopCont.id, "noblood", false));
}

function scrNTTEBloodTint(_actor) {
    static _dry = [Spider, LaserCrystal, InvSpider, FRInvCrystal, LightningCrystal, HyperCrystal,
        Turret, TechnoMancer, Van, Nothing, Nothing2, ScrapBossMissile];
    static _oil = [Sniper, Wolf, SnowBot, SnowTank, GoldSnowTank, SnowBotCar];
    static _rad = [RadMaggot, Crab, GoldScorpion, LilHunter, Guardian, ExploGuardian,
        DogGuardian, CrownGuardian];
    var _kind = _actor.object_index;
    if (array_contains(_dry, _kind) || instance_is(_actor, prop)) return -1;
    var _race = _actor[$ "race"] ?? -1;
    if (_race == Race.Robot || array_contains(_oil, _kind)) return make_color_rgb(31, 29, 27);
    if (_race == Race.Horror || array_contains(_rad, _kind)) return make_color_rgb(143, 253, 8);
    return make_color_rgb(163, 54, 42);
}

function scrNTTEBloodBeforeHit(_target, _amount) {
    if (_amount <= 0 || !scrNTTEBloodAllowed() || !instance_exists(_target)) return undefined;
    if (!(instance_is(_target, hitme) || instance_is(_target, Player))) return undefined;
    if (instance_is(id, ToxicGas) || instance_is(id, Lightning)
        || instance_is(id, Flame) || instance_is(id, TrapFire)) return undefined;
    if ((instance_is(id, Bolt) || instance_is(id, UltraGrenade)) && speed <= 0) return undefined;
    var _hp = _target[$ "hp"] ?? 0;
    if (!is_real(_hp) || _hp <= 0) return undefined;
    var _color = scrNTTEBloodTint(_target);
    if (_color < 0) return undefined;
    return { hp: _hp, x: _target.x, y: _target.y, color: _color };
}

function scrNTTEBloodAfterHit(_sample, _target, _result, _direction, _force, _amount) {
    if (is_undefined(_sample) || !_result) return;
    var _alive = instance_exists(_target);
    if (_alive && (_target[$ "hp"] ?? _sample.hp) >= _sample.hp) return;
    var _angle = is_real(_direction) ? _direction : direction;
    var _blast = instance_is(id, Explosion);
    with (scrNTTEBloodCanvas()) {
        var _speed = clamp(1 + abs(_force) * 0.5, 1, 6);
        scrNTTEBloodParticle(_sample.x, _sample.y, sprNTTEBloodStreak, _sample.color, _angle, _speed, 1);
        repeat (3) scrNTTEBloodParticle(_sample.x, _sample.y, sprNTTEBloodDamage, _sample.color,
            _angle - 45 + scrNTTEBloodRandom() * 90, _speed * 0.6, 0.8);
        if (!_alive || _target.hp <= 0) {
            scrNTTEBloodStamp(_sample.x, _sample.y, _sample.color, clamp(_amount / 5, 0.8, 1.8));
            if (_blast) {
                repeat (clamp(ceil(_amount / 3), 2, 8))
                    scrNTTEBloodParticle(_sample.x, _sample.y, sprNTTEBloodGore, _sample.color,
                        scrNTTEBloodRandom() * 360, 2 + scrNTTEBloodRandom() * 3, 1);
            }
        }
    }
}

function scrNTTEBloodTrackCorpse(_corpse, _source) {
    if (!scrNTTEBloodAllowed() || !instance_exists(_corpse)) return;
    var _color = scrNTTEBloodTint(_source);
    if (_color < 0) return;
    var _size = clamp(_corpse[$ "size"] ?? 1, 0.5, 4);
    with (scrNTTEBloodCanvas()) if (array_length(blood_corpses) < 64)
        array_push(blood_corpses, { actor: _corpse, color: _color, size: _size, pool: ceil(_size * 5) });
}

function scrNTTEBloodAbility(_player) {
    if (!scrNTTEBloodAllowed()) return;
    with (scrNTTEBloodCanvas()) scrNTTEBloodParticle(_player.x, _player.y, sprNTTEBloodStreak,
        make_color_rgb(163, 54, 42), scrNTTEBloodRandom() * 360, 3, 1);
}

function scrNTTEBloodGamble(_player) {
    if (!scrNTTEBloodAllowed()) return;
    with (scrNTTEBloodCanvas()) scrNTTEBloodStamp(_player.x + lengthdir_x(16, _player.gunangle),
        _player.y + lengthdir_y(16, _player.gunangle), make_color_rgb(163, 54, 42), 0.85);
}

function scrNTTEBloodStamp(_x, _y, _color, _scale = 1, _angle = undefined, _run = 1) {
    if (!position_meeting(_x, _y, Floor)) return;
    var _cell = string(floor(_x / 128)) + "/" + string(floor(_y / 128));
    var _marks = blood_cells[$ _cell];
    if (is_undefined(_marks)) {
        if (array_length(blood_cell_order) >= 96) {
            variable_struct_remove(blood_cells, blood_cell_order[0]);
            array_delete(blood_cell_order, 0, 1);
        }
        array_push(blood_cell_order, _cell);
        _marks = { stamps: [], next: 0 };
        blood_cells[$ _cell] = _marks;
    }
    var _mark = { x: _x, y: _y, color: _color, frame: floor(scrNTTEBloodRandom() * 6),
        sx: _scale * _run, sy: _scale, angle: _angle ?? (scrNTTEBloodRandom() * 360) };
    _marks.stamps[_marks.next] = _mark;
    _marks.next = (_marks.next + 1) mod 32;
}

function scrNTTEBloodParticle(_x, _y, _sprite, _color, _angle, _speed, _scale) {
    if (array_length(blood_particles) >= 128) return;
    var _frames = sprite_get_number(_sprite);
    array_push(blood_particles, { x: _x, y: _y, sprite: _sprite, color: _color, angle: _angle,
        speed: _speed, scale: _scale, age: 0, frames: _frames, life: 8 + _frames * 2 });
}

function scrNTTEBloodOnScreen(_x, _y) {
    return _x > view_xview - 32 && _x < view_xview + view_width + 32
        && _y > view_yview - 32 && _y < view_yview + view_height + 32;
}

function scrNTTEBloodWeapon(_weapon) {
    // Native IDs work regardless of the player's language.
    return _weapon == wep_blood_hammer || _weapon == wep_blood_cannon || _weapon == wep_blood_launcher;
}

function scrNTTEBloodEnvironment() {
    var _red = make_color_rgb(163, 54, 42), _acid = make_color_rgb(133, 222, 15);
    var _rad = make_color_rgb(143, 253, 8);
    with (BloodStreak) if (scrNTTEBloodOnScreen(x,y) && other.blood_samples > 0) {
        other.blood_samples--;
        with (other) scrNTTEBloodStamp(other.x, other.y, _red, 0.8, other.direction, 1.5);
    }
    with (AcidStreak) if (scrNTTEBloodOnScreen(x,y) && other.blood_samples > 0) {
        other.blood_samples--;
        with (other) scrNTTEBloodStamp(other.x, other.y, _acid, 0.65, other.direction, 1.5);
    }
    with (MeatExplosion) if (!(self[$ "ntte_blood_sampled"] ?? false) && scrNTTEBloodOnScreen(x,y)) {
        ntte_blood_sampled = true;
        with (other) repeat (3) scrNTTEBloodParticle(other.x, other.y, sprNTTEBloodStreak, _red,
            scrNTTEBloodRandom() * 360, 3, 1);
    }
    with (GuardianBullet) if (!(self[$ "ntte_blood_sampled"] ?? false) && scrNTTEBloodOnScreen(x,y)) {
        ntte_blood_sampled = true;
        with (other) scrNTTEBloodStamp(other.x, other.y, _acid, 0.6, other.direction);
    }
    with (ToxicGas) if (other.blood_samples > 0 && image_xscale < 0.2 && scrNTTEBloodOnScreen(x,y)) {
        other.blood_samples--;
        with (other) scrNTTEBloodStamp(other.x, other.y, _acid, 0.45);
    }
    with (NothingBeamParticle) if (other.blood_samples > 0 && scrNTTEBloodOnScreen(x,y)) {
        other.blood_samples--;
        with (other) if (scrNTTEBloodRandom() < 0.12) scrNTTEBloodStamp(other.x, other.y, _acid, 0.7);
    }
    with (HorrorBullet) if (sprite_index == sprHorrorBullet && other.blood_samples > 0 && scrNTTEBloodOnScreen(x,y)) {
        other.blood_samples--;
        with (other) if (scrNTTEBloodRandom() < 0.25) scrNTTEBloodStamp(other.x, other.y, _rad, 0.7);
    }
    with (HorrorBullet) if (sprite_index == sprHorrorBBullet && other.blood_samples > 0 && scrNTTEBloodOnScreen(x,y)) {
        other.blood_samples--;
        with (other) if (scrNTTEBloodRandom() < 0.2)
            scrNTTEBloodParticle(other.x, other.y, sprPortalL1, c_white, other.direction, 2, 1);
    }
    with (Rad) if (speed > 0.4 && other.blood_samples > 0 && scrNTTEBloodOnScreen(x,y)) {
        other.blood_samples--;
        with (other) if (scrNTTEBloodRandom() < 0.1) scrNTTEBloodStamp(other.x, other.y, _acid, 0.4);
    }
    with (LilHunterDie) if (scrNTTEBloodOnScreen(x,y)) {
        with (other) scrNTTEBloodStamp(other.x, other.y, _rad, 0.9, other.direction, 1.4);
    }
    with (Player) if (scrNTTEBloodWeapon(wep)) {
        with (other) if (scrNTTEBloodRandom() < 0.12) scrNTTEBloodStamp(other.x, other.y, _red, 0.65);
    }
    with (WepPickup) if (other.blood_samples > 0 && speed <= 0 && scrNTTEBloodOnScreen(x,y)
        && scrNTTEBloodWeapon(wep) && (self[$ "ntte_blood_pool"] ?? 0) < 12) {
        ntte_blood_pool = (self[$ "ntte_blood_pool"] ?? 0) + 1;
        other.blood_samples--;
        with (other) scrNTTEBloodStamp(other.x - 5 + scrNTTEBloodRandom() * 10, other.y, _red, 0.75);
    }
    if (GameCont.crown == Crown.Blood && current_frame mod 15 == 0)
        with (CrownPickup) if (scrNTTEBloodOnScreen(x,y))
            with (other) scrNTTEBloodStamp(other.x, other.y + 6, _red, 0.85);
}

function scrNTTEBloodStep() {
    if (!scrNTTEBloodAllowed()) {
        instance_destroy();
        return;
    }
    if (UberCont.paused || lockstep_stop) return;
    for (var _i = array_length(blood_particles) - 1; _i >= 0; --_i) {
        var _p = blood_particles[_i];
        _p.age += timescale;
        var _x = _p.x + lengthdir_x(_p.speed * timescale, _p.angle);
        var _y = _p.y + lengthdir_y(_p.speed * timescale, _p.angle);
        if (!position_meeting(_x, _y, Wall)) {
            _p.x = _x;
            _p.y = _y;
        } else _p.speed = 0;
        _p.speed = max(0, _p.speed - 0.24 * timescale);
        if (_p.age >= _p.life) {
            scrNTTEBloodStamp(_p.x, _p.y, _p.color, _p.scale, _p.angle);
            array_delete(blood_particles, _i, 1);
        }
    }
    blood_tick += timescale;
    if (blood_tick < 2) return;
    blood_tick = blood_tick mod 2;
    blood_samples = 32;
    scrNTTEBloodEnvironment();
    for (var _i = array_length(blood_corpses) - 1; _i >= 0; --_i) {
        var _c = blood_corpses[_i], _actor = _c.actor;
        if (!instance_exists(_actor) || _c.pool <= 0) {
            array_delete(blood_corpses, _i, 1);
            continue;
        }
        if (_actor.speed > 0.1) {
            scrNTTEBloodStamp(_actor.x, _actor.y, _c.color, 0.65 + _c.size * 0.2, _actor.direction, 1.5);
            continue;
        }
        _c.pool--;
        var _spread = 3 * _c.size;
        scrNTTEBloodStamp(_actor.x + (scrNTTEBloodRandom() * 2 - 1) * _spread,
            _actor.y + (scrNTTEBloodRandom() * 2 - 1) * _spread + 3, _c.color, 0.5 + _c.size * 0.28);
    }
}

function scrNTTEBloodDraw() {
    if (!UberCont.opt_ntte_blood) return;
    for (var _cy = floor((view_yview - 16) / 128); _cy <= floor((view_yview + view_height + 16) / 128); ++_cy) {
        for (var _cx = floor((view_xview - 16) / 128); _cx <= floor((view_xview + view_width + 16) / 128); ++_cx) {
            var _marks = blood_cells[$ (string(_cx) + "/" + string(_cy))];
            if (is_undefined(_marks)) continue;
            for (var _i = 0; _i < array_length(_marks.stamps); ++_i) {
                var _m = _marks.stamps[_i];
                draw_sprite_ext(sprNTTEBloodSplat, _m.frame, _m.x, _m.y, _m.sx, _m.sy, _m.angle, _m.color, 0.9);
            }
        }
    }
    for (var _i = 0; _i < array_length(blood_particles); ++_i) {
        var _p = blood_particles[_i];
        if (!scrNTTEBloodOnScreen(_p.x, _p.y)) continue;
        var _frame = _p.sprite == sprNTTEBloodGore ? floor(_p.angle) mod _p.frames : floor(_p.age * _p.frames / _p.life);
        draw_sprite_ext(_p.sprite, _frame, _p.x, _p.y, _p.scale, _p.scale,
            _p.angle + (_p.sprite == sprNTTEBloodGore ? _p.age * 9 : 0), _p.color, 1);
    }
}
