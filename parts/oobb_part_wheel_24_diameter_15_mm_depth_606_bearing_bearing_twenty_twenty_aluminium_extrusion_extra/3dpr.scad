// oobb_part_wheel_24_diameter_15_mm_depth_606_bearing_bearing_twenty_twenty_aluminium_extrusion_extra (3dpr, mm)
$fn = 144;
difference() {
  union() {
    translate([0, 0, 0]) cylinder(h=3.0, r=12.0);
    translate([0, 0, 3.0]) cylinder(h=4.5, r1=12.0, r2=8.0);
  }
    translate([0, 0, -1]) cylinder(h=9.5, r=7.2875);
    translate([0, 0, 1.5]) cylinder(h=7.0, r=8.575);
}
