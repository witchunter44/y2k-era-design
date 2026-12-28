// Metal letters stand in water and are mirrored in it. Letter heights come from title.png (python prerender.py --letters "TEXT" font.ttf).
// Loop: 6-8 frames, the clock moves the waves. Declare=PROP=width/height of title.png, Declare=NIGHT=1 for a cold version in chrome.
#include "materials.inc"
#ifndef (PROP) #declare PROP = 9; #end #ifndef (NIGHT) #declare NIGHT = 0; #end
camera { location <0,1.15,-14> look_at <0,.42,0> right x*image_width/image_height angle 8.25*image_width/image_height }
light_source { <-20,18,-22> rgb <1.2,1.15,1> } light_source { <10,2,-20> rgb <.4,.3,.2>*.7 shadowless } light_source { <-2,9,-5> rgb .45 shadowless }
#if (NIGHT) sky_sphere { pigment { gradient y color_map { [0 rgb <.05,.12,.28>] [.02 rgb <.7,.85,1>] [.06 rgb <.10,.22,.48>] [.2 rgb <.03,.06,.16>] [1 rgb <.01,.01,.04>] } } } #else sky_sphere { pigment { gradient y color_map { [0 rgb <.30,.12,.03>] [.015 rgb <1,.55,.15>] [.05 rgb <.50,.19,.04>] [.16 rgb <.16,.05,.015>] [1 rgb <.05,.02,.01>] } } } #end
plane { y,0 pigment { rgb (NIGHT?<.01,.02,.05>:<.035,.012,.004>) } finish { ambient .05 diffuse .15 specular .9 roughness .006 reflection .55 } normal { ripples .15 frequency 3.6 phase -clock turbulence .25 scale <1.1,1,2.6> translate <7,0,9> } }
#declare W = 1.12;
object { height_field { png "title.png" smooth water_level .02 translate <-.5,0,-.5> rotate -90*x scale <W*PROP,W,.62> } #if (NIGHT) texture { pigment { rgb <.80,.86,.95> } finish { ambient .34 diffuse .62 specular 1.2 roughness .02 metallic reflection { .30 metallic } } } #else texture { Gold } #end translate <0,W/2-.04,0> }
