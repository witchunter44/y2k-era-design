// A spinning sign: Declare=KIND=0 envelope, 1 the @ sign, 2 wire globe, 3 arrow, 4 star. 12 frames, with --alpha.
#include "materials.inc"
#ifndef (KIND) #declare KIND = 0; #end
camera { orthographic location <0,0,-20> right 2.9*x up 2.9*image_height/image_width*y look_at 0 } light_source { KeyLight } light_source { FillLight }
#declare Font = "cyrvetic.ttf";
#declare Thing = #switch (KIND)
 #case (0) union { box { <-1.1,-.75,-.07>,<1.1,.75,.07> pigment { rgb <.98,.93,.76> } finish { ambient .3 } } union { cylinder { <-1.1,.75,-.08>,<0,-.08,-.08>,.04 } cylinder { <1.1,.75,-.08>,<0,-.08,-.08>,.04 } cylinder { <-1.1,-.75,-.08>,<-.3,.12,-.08>,.025 } cylinder { <1.1,-.75,-.08>,<.3,.12,-.08>,.025 } pigment { rgb <.55,.35,.12> } } sphere { <0,-.08,-.08>,.20 scale <1,1,.6> pigment { rgb <.85,.05,.03> } finish { specular 1 roughness .02 ambient .3 } } box { <.55,.28,.07>,<.98,.64,.09> pigment { rgb <.15,.45,.7> } } box { <-.8,-.05,.07>,<.1,.02,.09> pigment { rgb .2 } } box { <-.8,-.27,.07>,<.3,-.20,.09> pigment { rgb .2 } } } #break
 #case (1) text { ttf Font "@" .3,0 translate <-.5,-.28,-.15> scale <2.0,2.0,1.4> texture { Plastic } } #break
 #case (2) union { sphere { 0,.95 pigment { Tint } finish { ambient .2 specular .8 roughness .02 } } #declare I=0; #while (I<6) torus { .97,.03 rotate 90*x rotate I*30*y } #declare I=I+1; #end torus { .97,.03 } torus { .84,.03 translate .48*y } torus { .84,.03 translate -.48*y } torus { 1.22,.07 rotate <18,0,22> texture { Chrome } } pigment { rgb 1 } finish { ambient .4 } } #break
 #case (3) prism { linear_spline -.16,.16,8, <-1,.32>,<.1,.32>,<.1,.85>,<1.1,0>,<.1,-.85>,<.1,-.32>,<-1,-.32>,<-1,.32> rotate -90*x texture { Plastic } } #break
 #else prism { linear_spline -.18,.18,11, #declare I=0; #while (I<10) <cos(pi/2+I*pi/5)*(mod(I,2)?.46:1.1), sin(pi/2+I*pi/5)*(mod(I,2)?.46:1.1)>, #declare I=I+1; #end <0,1.1> rotate -90*x texture { Gold } } #end
object { Thing rotate clock*360*y rotate -12*x }
