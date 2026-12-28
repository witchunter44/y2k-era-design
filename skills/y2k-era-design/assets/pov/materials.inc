// materials.inc: materials and light used in web renders around 1997-2003.
// The key to metal is the sky reflected in it: dark bottom, bright horizon, cool top.
#version 3.7;
global_settings { assumed_gamma 1.8 max_trace_level 14 }
#default { finish { ambient .18 diffuse .72 } }
#ifndef (KR) #declare KR = 1; #end #ifndef (KG) #declare KG = .45; #end #ifndef (KB) #declare KB = .05; #end   // leading colour: Declare=KR=.2 and so on
#declare Tint = rgb <KR,KG,KB>;
#declare StudioSky = sky_sphere { pigment { gradient y color_map { [0 rgb <.05,.06,.09>] [.44 rgb <.16,.19,.26>] [.495 rgb <.10,.12,.17>] [.505 rgb 1] [.60 rgb <.80,.88,.97>] [1 rgb <.30,.45,.70>] } scale 2 translate -1 } }
#declare SunsetSky = sky_sphere { pigment { gradient y color_map { [0 rgb <.10,.04,.02>] [.46 rgb <.30,.16,.08>] [.5 rgb <1,.86,.6>] [.62 rgb <.95,.9,.8>] [1 rgb <.35,.45,.6>] } scale 2 translate -1 } }
#declare Chrome = texture { pigment { rgb <.62,.65,.70> } finish { ambient .05 diffuse .22 specular 1 roughness .006 metallic reflection { .72 metallic } } }
#declare Gold = texture { pigment { rgb <1,.72,.22> } finish { ambient .28 diffuse .60 specular 1.1 roughness .03 metallic reflection { .24 metallic } } normal { bumps .05 scale .03 } }
#declare Brass = texture { pigment { rgb <.86,.60,.22> } finish { ambient .12 diffuse .42 specular .8 roughness .02 metallic reflection { .42 metallic } } normal { bumps .06 scale .12 } }
#declare ClearPlastic = texture { pigment { color Tint + <0,0,0,0,0> filter .62 } finish { ambient .22 diffuse .45 specular 1.2 roughness .004 reflection { .05,.45 fresnel on } conserve_energy } }
#declare Plastic = texture { pigment { Tint } finish { ambient .22 diffuse .7 specular .9 roughness .01 reflection { .03,.25 fresnel on } conserve_energy } }
#declare GlassInside = interior { ior 1.35 fade_distance 1.6 fade_power 1001 fade_color Tint }
#declare KeyLight = light_source { <-14,18,-22> rgb <1.1,1.06,1> }
#declare FillLight = light_source { <10,3,-20> rgb <.32,.36,.45> shadowless }
