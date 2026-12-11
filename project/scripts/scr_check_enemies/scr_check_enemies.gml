/// @function scr_check_enemies
/// @param amount=0
function scr_check_enemies(_amount = 0) {
    // Every remaining match can only increase the count. Busy rooms usually
    // answer after the first hostile; keep reading live state as needed.
    var _count=0
    with (enemy) {
        if (team==team_player || instance_is(id,Van) || instance_is(id,BigDogMissile)) continue
        if (++_count>_amount) return true;
    }
    // Transforming enemies may not have their combat fields until they hatch.
    with (becomenemy) {
        if (variable_instance_exists(id,"team") && team==team_player) continue
        // A dormant van reservation is not an arriving hostile. It can only
        // arm after a police death; counting it can lock an otherwise empty room.
        if(object_index==WantVan && !canspawn) continue
        if (++_count>_amount) return true;
    }
// BEGIN FRONTIER PENDING POLICE CLEAR
_count+=scrFRPendingPoliceCount();
// END FRONTIER PENDING POLICE CLEAR
    return _count>_amount
}
