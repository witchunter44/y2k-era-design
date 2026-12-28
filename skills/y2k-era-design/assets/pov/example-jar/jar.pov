#include "common.inc"
// Run: copy this folder, make the planks: python textures.py wood -o wood.png --color 663322 --size 160 --colors 0
// python prerender.py jar.pov -o fish.gif --size 156x93 --frames 8 --ms 140 -D NR=1 WL=1 --label Fish --xy 66 64 --color a00000 --shadow fffbe0
// NR 0..6 picks the specimen, WL 0/1 dark or lit. Frame 156x93: 1 unit = 20 px
camera { location <0,2.2,-40> look_at <0,-.02,0> right x*image_width/image_height angle 11.12 }
light_source { <-16,20,-26> rgb <1.0,.95,.82>*(WL?.75:.95) } light_source { <14,6,-30> rgb <.35,.38,.5>*.6 shadowless }
sky_sphere { Sky }
box { <-8,-6,1.7>,<8,6,2> pigment { image_map { png "wood.png" map_type 0 } scale <8,8,1> translate <-3.9,-3.4,0> } finish { ambient .2 diffuse .72 } normal { granite .12 scale .4 } }
union { box { <-8,-2.28,-2.1>,<8,-1.78,1.7> } texture { pigment { wood turbulence .06 octaves 3 color_map { [0 rgb <.60,.36,.18>] [.6 rgb <.50,.27,.12>] [1 rgb <.33,.16,.07>] } scale .16 rotate <2,88,0> translate <0,3,1> } finish { ambient .15 diffuse .75 specular .25 roughness .05 } normal { wood .3 turbulence .06 scale .16 rotate <2,88,0> translate <0,3,1> } } }
#declare Jar = lathe { cubic_spline 11, <0,-.1>,<0,0>,<1.35,0>,<1.62,.12>,<1.70,.45>,<1.70,2.25>,<1.62,2.62>,<1.36,2.86>,<1.33,3.05>,<0,3.05>,<0,3.2> }
#declare Tea = lathe { cubic_spline 10, <0,-.1>,<0,.10>,<1.28,.10>,<1.54,.22>,<1.61,.5>,<1.61,2.2>,<1.50,2.55>,<1.30,2.70>,<0,2.72>,<0,2.8> }
#declare Specimen = #switch (NR)
 #case (0) union { object { Neon scale .92 rotate <0,12,6> translate <.12,1.95,-.55> } object { Neon scale .62 rotate <0,-10,-5> translate <-.42,1.30,-.2> } } #break
 #case (1) object { Angelfish scale .66 rotate <0,14,3> translate <.05,1.72,-.45> } #break
 #case (2) union { object { Leaf scale .84 rotate <-8,0,24> translate <-.42,1.72,-.45> } object { Cone scale .72 rotate <0,0,-14> translate <.82,1.75,-.55> } } #break
 #case (3) object { Camera_ scale .86 rotate <8,-14,0> translate <0,1.78,-.35> } #break
 #case (4) object { Calculator scale .82 rotate <-6,14,-10> translate <0,1.70,-.55> } #break
 #case (5) object { Book scale .86 rotate <-10,0,7> translate <-.05,1.78,-.5> } #break
 #else object { Chain scale .82 rotate <0,0,-6> translate <-.02,1.80,-.5> } #end
union {
  object { Jar pigment { rgbf <1,1,.97,.96> } finish { ambient 0 diffuse .06 specular 1 roughness .004 reflection { .04,.34 fresnel on } conserve_energy } interior { ior 1.12 } }
  object { Tea pigment { rgbf <1,.72,.34,.92> } finish { ambient (WL?.30:.03) diffuse .12 } interior { ior 1.06 fade_distance (WL?3.2:2.1) fade_power 1001 fade_color <.98,.62,.24> } }
  #declare F=2*pi*clock;
  object { Specimen no_shadow #if (NR=0) translate <.10*sin(F),.07*cos(F),0> #end #if (NR=1) translate <0,-1.72,0> rotate 26*sin(F)*y translate <.05*cos(F),1.72+.05*sin(F),0> #end #if (NR=2) translate <0,-1.72,0> rotate <0,30*sin(F),6*cos(F)> translate <0,1.72+.08*sin(F),0> #end #if (NR=3) translate <0,-1.78,0> rotate <10*sin(F),34*cos(F),0> translate <0,1.78,0> #end #if (NR=4) translate <0,-1.70,0> rotate <0,30*sin(F),0> translate <0,1.70+.05*cos(F),0> #end #if (NR=5) translate <0,-1.78,0> rotate <0,26*sin(F),4*cos(F)> translate <0,1.78,0> #end #if (NR=6) translate <0,-1.80,0> rotate <24*sin(F),12*cos(F),0> translate <0,1.80,0> #end translate -.62*z }
  difference { cylinder { <0,2.98,0>,<0,3.62,0>,1.52 } cylinder { <0,2.9,0>,<0,3.05,0>,1.4 } texture { Brass } } #declare I=0; #while (I<44) cylinder { <0,3.06,-1.52>,<0,3.50,-1.52>,.05 rotate I*360/44*y texture { Brass } } #declare I=I+1; #end torus { 1.46,.07 translate 3.60*y texture { Brass } }
  difference { cylinder { <0,.24,0>,<0,.98,0>,1.735 } cylinder { <0,.1,0>,<0,1.2,0>,1.715 } plane { -z,-.0 rotate 0 } box { <-1.56,0,-3>,<1.56,2,3> inverse } pigment { rgb <.96,.92,.78> } finish { ambient (WL?.5:.26) diffuse .62 } normal { bumps .12 scale .06 } }
  translate -1.78*y }
#if (WL) light_source { <-1,3.2,-6> rgb <1.1,.95,.7>*.8 shadowless } light_source { <0,1.2,1.3> rgb <1.6,1.0,.4>*1.2 fade_distance 1.3 fade_power 2 shadowless } #end
