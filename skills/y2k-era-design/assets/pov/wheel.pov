#include "materials.inc"
// UrBling, around 2004: a chrome wheel with a spinning cover in a wet garage. Five spokes, so 72 degrees make a loop: 8 frames.
// Declare=ANG=47 SIDE=1.7 LOOK=2.75 fit a 760x400 page header with room on the left; the defaults suit 360x296. Bright panels behind the camera make the chrome.
#ifndef (ANG) #declare ANG = 34; #end #ifndef (LOOK) #declare LOOK = 2.72; #end #ifndef (SIDE) #declare SIDE = 0; #end
global_settings { max_trace_level 6 }
camera { location <-3.4-SIDE,2.5,-13> look_at <-SIDE,LOOK,0> right x*image_width/image_height angle ANG }
light_source { <-9,13,-12> rgb <1.15,1.05,.95> } light_source { <9,5,-9> rgb <1,.42,.10>*.9 shadowless } light_source { <0,3,5> rgb <1,.3,.05>*1.2 fade_distance 5 fade_power 2 }
#macro Panel(K,W1,H1) box { <-W1,-H1,0>,<W1,H1,.1> pigment { gradient y color_map { [0 rgb K*.15] [.5 rgb K*.9] [.55 rgb K*1.3] [1 rgb K] } translate -.5*y scale 2*H1 } finish { ambient 1 diffuse 0 } no_image no_shadow } #end
object { Panel(<1,1,1.05>,9,8) rotate -58*y translate <-24,7,-12> } object { Panel(<1.1,.55,.16>,8,7) rotate 52*y translate <22,6,-16> } object { Panel(<.75,.8,.95>,10,2.2) translate <0,14,-26> }
sky_sphere { pigment { gradient y color_map { [0 rgb <.02,.015,.01>] [.02 rgb <1,.52,.16>] [.07 rgb <.42,.13,.03>] [.16 rgb <.03,.025,.03>] [.34 rgb <.06,.06,.08>] [.36 rgb <.95,.97,1>] [.5 rgb <.95,.97,1>] [.52 rgb <.12,.13,.17>] [1 rgb <.02,.02,.03>] } } }
plane { y,-.02 pigment { granite scale 3 color_map { [0 rgb .025] [1 rgb .10] } } finish { ambient .02 diffuse .5 specular .5 roughness .02 reflection .34 } normal { granite .10 scale 2.4 } }
plane { -z,-6 pigment { brick rgb <.045,.04,.04>, rgb <.20,.085,.045> brick_size <1.5,.52,.8> mortar .055 } finish { ambient .03 diffuse .75 } normal { granite .35 scale .5 } }
#declare Chrome_ = texture { pigment { rgb <.62,.64,.68> } finish { ambient .06 diffuse .28 specular 1.4 roughness .008 metallic reflection { .78 metallic } } }
#declare Rubber = texture { pigment { rgb .035 } finish { ambient .03 diffuse .6 specular .35 roughness .07 } normal { radial .5 frequency 60 rotate 90*x } }
#declare Spoke = intersection { prism { linear_spline -.16,.16,8, <-.20,.22>,<-.13,.9>,<-.30,1.34>,<0,1.52>,<.30,1.34>,<.13,.9>,<.20,.22>,<-.20,.22> rotate -90*x } plane { <-.46,0,-1>,.09 } plane { <.46,0,-1>,.09 } }
#declare Wheel = union {
  torus { 1.80,.36 rotate 90*x scale <1,1,1.55> texture { Rubber } }
  torus { 1.60,.085 rotate 90*x translate -.44*z texture { Chrome_ } } torus { 1.44,.05 rotate 90*x translate -.36*z texture { Chrome_ } }
  difference { cylinder { -.40*z,.42*z,1.58 } cylinder { -.5*z,.2*z,1.46 } texture { Chrome_ } }
  cylinder { .14*z,.16*z,1.46 pigment { rgb .02 } finish { ambient 0 diffuse .2 } }
  #declare I=0; #while (I<10) object { box { <-.07,.2,-.05>,<.07,1.46,.05> } rotate <0,0,I*36+18> translate -.02*z texture { Chrome_ } } #declare I=I+1; #end
  union { #declare I=0; #while (I<5) object { Spoke rotate I*72*z } #declare I=I+1; #end cylinder { -.26*z,.1*z,.36 } sphere { 0,.30 scale <1,1,.55> translate -.26*z }
    #declare I=0; #while (I<5) #declare K=0; #while (K<5) sphere { <0,.50+K*.17,-.18>,.052 rotate I*72*z pigment { rgb <1,.97,.9> } finish { ambient .5 specular 2 roughness .003 reflection .3 } } #declare K=K+1; #end #declare I=I+1; #end
    texture { Chrome_ } rotate -clock*72*z translate -.36*z }
  #declare I=0; #while (I<36) sphere { <0,1.60,-.52>,.045 rotate I*10*z pigment { rgb <1,.95,.85> } finish { ambient .55 specular 2 roughness .003 } } #declare I=I+1; #end }
object { Wheel rotate 14*y translate <0,2.16,0> }
