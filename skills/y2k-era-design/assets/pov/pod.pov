#include "materials.inc"
// Y2K futurism, around 2001: a three-lobed body of ice-blue plastic in a clear ring. 120 degrees make a loop: 12 frames.
// Declare=ANG=... and Declare=SIDE=... (moves the object to the right) fit it into a page header.
#ifndef (ANG) #declare ANG = 30; #end #ifndef (SIDE) #declare SIDE = 0; #end
global_settings { max_trace_level 9 }
camera { location <-SIDE,3.2,-15> look_at <-SIDE,.05,0> right x*image_width/image_height angle ANG }
light_source { <-10,16,-14> rgb 1.15 } light_source { <12,4,-12> rgb <.35,.55,.8> shadowless }
sky_sphere { pigment { gradient y color_map { [0 rgb <.80,.88,.96>] [.03 rgb <.16,.26,.42>] [.10 rgb <.52,.70,.88>] [.3 rgb <.93,.97,1>] [.62 rgb <1,1,1>] [.64 rgb <.62,.76,.90>] [1 rgb <.80,.90,1>] } } }
plane { y,-2.35 pigment { rgb <.90,.95,1> } finish { ambient .42 diffuse .55 reflection .16 } }
#declare Ice = material { texture { pigment { rgbf <.72,.90,1,.90> } finish { ambient .05 diffuse .12 specular 1.3 roughness .004 reflection { .05,.75 fresnel on } conserve_energy } } interior { ior 1.22 fade_distance 1.7 fade_power 1001 fade_color <.10,.52,.92> } }
#declare Mercury = texture { pigment { rgb <.74,.80,.87> } finish { ambient .08 diffuse .22 specular 1.4 roughness .006 metallic reflection { .80 metallic } } }
union {
  blob { threshold .5 #declare I=0; #while (I<3) sphere { <0,1.42,0>,1.75,1.25 rotate I*120*z } cylinder { <0,0,0>,<0,1.42,0>,1.0,.8 rotate I*120*z } #declare I=I+1; #end material { Ice } }
  #declare I=0; #while (I<3) sphere { <0,1.46,0>,.42 rotate I*120*z texture { pigment { rgb <1,.46,.04> } finish { ambient .42 diffuse .6 specular 1 roughness .01 reflection .12 } } } #declare I=I+1; #end
  blob { threshold .5 sphere { 0,1.0,1.4 } #declare I=0; #while (I<3) sphere { <0,.62,0>,.55,1.1 rotate I*120*z } #declare I=I+1; #end texture { Mercury } }
  rotate -clock*120*z rotate <-14,-20,0> }
union { torus { 2.72,.15 rotate 90*x } torus { 3.02,.05 rotate 90*x } #declare I=0; #while (I<3) sphere { <0,2.72,0>,.30 rotate <0,0,I*120+60> } #declare I=I+1; #end texture { Mercury } rotate <-14,-20,0> scale <1,.9,1> }
