// oobb_part_wheel_3_diameter_9_mm_depth_606_bearing (true, mm)
$fn = 144;
difference() {
  union() {
    translate([0, 0, 0]) cylinder(h=4.5, r=22.0);
    translate([60.0, 0, 0]) cylinder(h=4.5, r=22.0);
  }
    translate([0, 0, -1]) cylinder(h=6.5, r=7.25);
    translate([0, 0, 1.5]) cylinder(h=4.0, r=8.5);
    translate([-15.0, -7.5, -1]) cylinder(h=6.5, r=1.8);
    translate([-15.0, -7.5, -0.1]) rotate([0, 0, 30]) cylinder(h=2.6, r=3.1735, $fn=6);
    translate([-15.0, 0.0, -1]) cylinder(h=6.5, r=3);
    translate([-15.0, 7.5, -1]) cylinder(h=6.5, r=1.5);
    translate([-7.5, -15.0, -1]) cylinder(h=6.5, r=1.5);
    translate([-7.5, 15.0, -1]) cylinder(h=6.5, r=1.8);
    translate([-7.5, 15.0, -0.1]) cylinder(h=2.0, r1=2.9823529411764707, r2=1.3352941176470587);
    translate([0.0, -15.0, -1]) cylinder(h=6.5, r=3);
    translate([0.0, 15.0, -1]) cylinder(h=6.5, r=3);
    translate([7.5, -15.0, -1]) cylinder(h=6.5, r=1.8);
    translate([7.5, -15.0, -0.1]) cylinder(h=2.0, r1=2.9823529411764707, r2=1.3352941176470587);
    translate([7.5, 15.0, -1]) cylinder(h=6.5, r=1.5);
    translate([15.0, -7.5, -1]) cylinder(h=6.5, r=1.5);
    translate([15.0, 0.0, -1]) cylinder(h=6.5, r=3);
    translate([15.0, 7.5, -1]) cylinder(h=6.5, r=1.8);
    translate([15.0, 7.5, -0.1]) rotate([0, 0, 30]) cylinder(h=2.6, r=3.1735, $fn=6);
    translate([0, 0, 4.5]) rotate_extrude() translate([22.0, 0]) circle(r=2.5, $fn=96);
    translate([60.0, 0, -1]) cylinder(h=6.5, r=7.25);
    translate([60.0, 0, 1.5]) cylinder(h=4.0, r=8.5);
    translate([45.0, 7.5, -1]) cylinder(h=6.5, r=1.8);
    translate([45.0, 7.5, -0.1]) cylinder(h=2.0, r1=2.9823529411764707, r2=1.3352941176470587);
    translate([45.0, -0.0, -1]) cylinder(h=6.5, r=3);
    translate([45.0, -7.5, -1]) cylinder(h=6.5, r=1.5);
    translate([52.5, 15.0, -1]) cylinder(h=6.5, r=1.5);
    translate([52.5, -15.0, -1]) cylinder(h=6.5, r=1.8);
    translate([52.5, -15.0, -0.1]) rotate([0, 0, 0]) cylinder(h=2.6, r=3.1735, $fn=6);
    translate([60.0, 15.0, -1]) cylinder(h=6.5, r=3);
    translate([60.0, -15.0, -1]) cylinder(h=6.5, r=3);
    translate([67.5, 15.0, -1]) cylinder(h=6.5, r=1.8);
    translate([67.5, 15.0, -0.1]) rotate([0, 0, 0]) cylinder(h=2.6, r=3.1735, $fn=6);
    translate([67.5, -15.0, -1]) cylinder(h=6.5, r=1.5);
    translate([75.0, 7.5, -1]) cylinder(h=6.5, r=1.5);
    translate([75.0, -0.0, -1]) cylinder(h=6.5, r=3);
    translate([75.0, -7.5, -1]) cylinder(h=6.5, r=1.8);
    translate([75.0, -7.5, -0.1]) cylinder(h=2.0, r1=2.9823529411764707, r2=1.3352941176470587);
    translate([60.0, 0, 4.5]) rotate_extrude() translate([22.0, 0]) circle(r=2.5, $fn=96);
}
