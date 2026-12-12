// oobb_part_wheel_1_diameter_6_mm_depth_314_oring_type (3dpr, mm)
$fn = 144;
difference() {
  union() {
    translate([0, 0, 0]) cylinder(h=6, r=11.875);
  }
    translate([0, 0, 3.0]) rotate_extrude() translate([12.875, 0]) circle(r=2.665, $fn=96);
}
