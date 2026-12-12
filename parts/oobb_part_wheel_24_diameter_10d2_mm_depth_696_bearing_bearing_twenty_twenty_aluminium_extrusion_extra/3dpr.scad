// oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra (3dpr, mm)
$fn = 144;
difference() {
  union() {
    translate([0, 0, 0]) cylinder(h=3.0, r=12.0);
    translate([0, 0, 3.0]) cylinder(h=2.0999999999999996, r1=12.0, r2=8.0);
  }
    translate([0, 0, -1]) cylinder(h=7.1, r=5.775);
    translate([0, 0, 0.09999999999999964]) cylinder(h=6.0, r=7.55);
}
