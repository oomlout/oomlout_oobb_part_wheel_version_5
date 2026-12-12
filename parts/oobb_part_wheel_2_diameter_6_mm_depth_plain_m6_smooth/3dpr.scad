// oobb_part_wheel_2_diameter_6_mm_depth_plain_m6_smooth (3dpr, mm)
$fn = 144;
difference() {
  union() {
    translate([0, 0, 0]) cylinder(h=6, r=14.5);
  }
    translate([-7.5, -7.5, 0]) translate([0,0,-1]) cylinder(h=8, r=1.8, $fn=64);
    translate([-7.5, 0.0, 0]) translate([0,0,-1]) cylinder(h=8, r=1.8, $fn=64);
    translate([-7.5, 7.5, 0]) translate([0,0,-1]) cylinder(h=8, r=1.8, $fn=64);
    translate([0.0, -7.5, 0]) translate([0,0,-1]) cylinder(h=8, r=1.8, $fn=64);
    translate([0.0, 0.0, 0]) translate([0,0,-1]) cylinder(h=8, r=3.25, $fn=64);
    translate([0.0, 7.5, 0]) translate([0,0,-1]) cylinder(h=8, r=1.8, $fn=64);
    translate([7.5, -7.5, 0]) translate([0,0,-1]) cylinder(h=8, r=1.8, $fn=64);
    translate([7.5, 0.0, 0]) translate([0,0,-1]) cylinder(h=8, r=1.8, $fn=64);
    translate([7.5, 7.5, 0]) translate([0,0,-1]) cylinder(h=8, r=1.8, $fn=64);
}
