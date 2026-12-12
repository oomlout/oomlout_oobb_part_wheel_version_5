// oobb_part_wheel_3_diameter_9_mm_depth_606_bearing (3dpr, mm)
$fn = 144;
difference() {
  union() {
    translate([0, 0, 0]) cylinder(h=4.5, r=22.0);
    translate([60.0, 0, 0]) cylinder(h=4.5, r=22.0);
  }
    translate([0, 0, -1]) cylinder(h=6.5, r=7.2875);
    translate([0, 0, 1.5]) cylinder(h=4.0, r=8.575);
    translate([-15.0, -7.5, -1]) cylinder(h=6.5, r=1.8);
    translate([-15.0, -7.5, -0.1]) rotate([0, 0, 30]) cylinder(h=2.6, r=3.462, $fn=6);
    translate([-14.890544456622768, -11.189582562299426, 2.49]) rotate([0, 0, 30]) cube([3.5, 6.5, 0.31]);
    translate([-15.640544456622768, -9.890544456622768, 2.79]) rotate([0, 0, 30]) cube([3.5, 3.5, 0.31]);
    translate([-15.0, 0.0, -1]) cylinder(h=6.5, r=3.25);
    translate([-15.0, 7.5, -1]) cylinder(h=6.5, r=1.8);
    translate([-7.5, -15.0, -1]) cylinder(h=6.5, r=1.8);
    translate([-7.5, 15.0, -1]) cylinder(h=6.5, r=1.8);
    translate([-7.5, 15.0, -0.1]) cylinder(h=2.1999999999999997, r1=3.694736842105263, r2=1.6105263157894738);
    translate([0.0, -15.0, -1]) cylinder(h=6.5, r=3.25);
    translate([0.0, 15.0, -1]) cylinder(h=6.5, r=3.25);
    translate([7.5, -15.0, -1]) cylinder(h=6.5, r=1.8);
    translate([7.5, -15.0, -0.1]) cylinder(h=2.1999999999999997, r1=3.694736842105263, r2=1.6105263157894738);
    translate([7.5, 15.0, -1]) cylinder(h=6.5, r=1.8);
    translate([15.0, -7.5, -1]) cylinder(h=6.5, r=1.8);
    translate([15.0, 0.0, -1]) cylinder(h=6.5, r=3.25);
    translate([15.0, 7.5, -1]) cylinder(h=6.5, r=1.8);
    translate([15.0, 7.5, -0.1]) rotate([0, 0, 30]) cylinder(h=2.6, r=3.462, $fn=6);
    translate([15.109455543377232, 3.810417437700574, 2.49]) rotate([0, 0, 30]) cube([3.5, 6.5, 0.31]);
    translate([14.359455543377232, 5.109455543377232, 2.79]) rotate([0, 0, 30]) cube([3.5, 3.5, 0.31]);
    translate([0, 0, 4.5]) rotate_extrude() translate([22.0, 0]) circle(r=2.5, $fn=96);
    translate([60.0, 0, -1]) cylinder(h=6.5, r=7.2875);
    translate([60.0, 0, 1.5]) cylinder(h=4.0, r=8.575);
    translate([45.0, 7.5, -1]) cylinder(h=6.5, r=1.8);
    translate([45.0, 7.5, -0.1]) cylinder(h=2.1999999999999997, r1=3.694736842105263, r2=1.6105263157894738);
    translate([45.0, -0.0, -1]) cylinder(h=6.5, r=3.25);
    translate([45.0, -7.5, -1]) cylinder(h=6.5, r=1.8);
    translate([52.5, 15.0, -1]) cylinder(h=6.5, r=1.8);
    translate([52.5, -15.0, -1]) cylinder(h=6.5, r=1.8);
    translate([52.5, -15.0, -0.1]) rotate([0, 0, 0]) cylinder(h=2.6, r=3.462, $fn=6);
    translate([50.75, -18.25, 2.49]) rotate([0, 0, 0]) cube([3.5, 6.5, 0.31]);
    translate([50.75, -16.75, 2.79]) rotate([0, 0, 0]) cube([3.5, 3.5, 0.31]);
    translate([60.0, 15.0, -1]) cylinder(h=6.5, r=3.25);
    translate([60.0, -15.0, -1]) cylinder(h=6.5, r=3.25);
    translate([67.5, 15.0, -1]) cylinder(h=6.5, r=1.8);
    translate([67.5, 15.0, -0.1]) rotate([0, 0, 0]) cylinder(h=2.6, r=3.462, $fn=6);
    translate([65.75, 11.75, 2.49]) rotate([0, 0, 0]) cube([3.5, 6.5, 0.31]);
    translate([65.75, 13.25, 2.79]) rotate([0, 0, 0]) cube([3.5, 3.5, 0.31]);
    translate([67.5, -15.0, -1]) cylinder(h=6.5, r=1.8);
    translate([75.0, 7.5, -1]) cylinder(h=6.5, r=1.8);
    translate([75.0, -0.0, -1]) cylinder(h=6.5, r=3.25);
    translate([75.0, -7.5, -1]) cylinder(h=6.5, r=1.8);
    translate([75.0, -7.5, -0.1]) cylinder(h=2.1999999999999997, r1=3.694736842105263, r2=1.6105263157894738);
    translate([60.0, 0, 4.5]) rotate_extrude() translate([22.0, 0]) circle(r=2.5, $fn=96);
}
