// oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing (3dpr, mm)
$fn = 144;
difference() {
  union() {
    translate([0, 0, 0]) cylinder(h=7.5, r=12.625);
  }
    translate([0, 0, -1]) cylinder(h=9.5, r=7.2875);
    translate([0, 0, 0.75]) cylinder(h=7.75, r=8.575);
    translate([0, 0, 3.75]) rotate_extrude() translate([12.625, 0]) circle(r=2.5, $fn=96);
}
