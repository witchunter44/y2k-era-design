// Y2K capsule: a navigation button of clear plastic in a chrome frame. White background, shadow on the ground.
// Declare=KR=.1 Declare=KG=.6 Declare=KB=1 changes the colour, Declare=LIT=1 draws the hovered/pressed state (lit from inside).
#include "materials.inc"
#ifndef (LIT) #declare LIT = 0; #end
#declare A = image_width/image_height; #declare WH = 2.75; #declare Dl = max(.25, WH*A/2-1.22);   // length follows from the proportions of the picture
camera { location <0,3.0,-30> look_at <0,-.06,0> right x*A angle degrees(2*atan2(WH*A/2,30.15)) }
light_source { KeyLight } light_source { FillLight } sky_sphere { StudioSky }
plane { y,-1.12 pigment { rgb .97 } finish { ambient .42 diffuse .62 reflection .06 } }
#macro Capsule(R,L) merge { cylinder { <-L,0,0>,<L,0,0>,R } sphere { <-L,0,0>,R } sphere { <L,0,0>,R } } #end
object { Capsule(.80,Dl) texture { ClearPlastic } interior { GlassInside } }
object { Capsule(.52,Dl*.93) pigment { rgb 1 filter .25 } finish { ambient (LIT?1.0:.45) diffuse .5 } translate .06*z }
#declare P = difference { object { Capsule(1.0,Dl) scale <1,1,.8> } object { Capsule(.80,Dl) scale <1,1,3> } box { <-20,-5,-5>,<20,5,-.62> } box { <-20,-5,.62>,<20,5,5> } }
object { P texture { Chrome } }
#declare I=-1; #while (I<2) sphere { <I*(Dl+.90),0,-.62>,.075 texture { Chrome } } #declare I=I+2; #end
#if (LIT) light_source { <0,0,-1.6> Tint*.9 fade_distance 2 fade_power 2 shadowless } #end
