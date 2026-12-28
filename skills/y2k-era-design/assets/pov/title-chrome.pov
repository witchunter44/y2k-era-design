// Chiselled chrome lettering with a warm horizon in it, for blackletter and stencil titles. Letter heights come from title.png
// (python prerender.py --letters "TEXT" font.ttf). Declare=PROP=width/height of title.png. Declare=MASK=1 renders the same letters in
// white on black: use that picture as the alpha channel, then add a black and a gold outline.
#include "materials.inc"
#ifndef (MASK) #declare MASK = 0; #end
camera { orthographic location <0,0,-20> right 10*x up 10*image_height/image_width*y look_at 0 }
#if (MASK) background { rgb 0 } #else light_source { <-14,18,-22> rgb 1.2 } light_source { <12,-4,-18> rgb <1,.4,.08>*.8 shadowless }
sky_sphere { pigment { gradient y color_map { [0 rgb <.30,.10,.02>] [.40 rgb <1,.55,.18>] [.485 rgb <.16,.05,.02>] [.5 rgb <.03,.03,.05>] [.515 rgb 1] [.70 rgb <.72,.82,.95>] [1 rgb <.25,.32,.45>] } scale 2 translate -1 } } #end
object { height_field { png "title.png" smooth water_level .02 translate <-.5,0,-.5> rotate -90*x scale <9.7,9.7/PROP,.75> } #if (MASK) pigment { rgb 1 } finish { ambient 3 diffuse 0 } #else pigment { rgb <.78,.80,.84> } finish { ambient .10 diffuse .30 specular 1.3 roughness .012 metallic reflection { .85 metallic } } #end rotate -10*x }
