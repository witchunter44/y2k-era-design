#version 3.7;
#include "colors.inc"
#include "metals.inc"
#include "woods.inc"
#include "textures.inc"
#include "leaf.inc"
global_settings { assumed_gamma 1.8 max_trace_level 14 ambient_light rgb 1 }
#default { finish { ambient .16 diffuse .75 } }
#declare Sky = sky_sphere { pigment { gradient y color_map { [0 rgb <.10,.04,.02>] [.46 rgb <.30,.16,.08>] [.5 rgb <1,.86,.6>] [.62 rgb <.95,.9,.8>] [1 rgb <.35,.45,.6>] } scale 2 translate -1 } }
#declare Brass = texture { pigment { rgb <.86,.60,.22> } finish { ambient .12 diffuse .42 specular .8 roughness .02 metallic reflection { .42 metallic } } normal { bumps .06 scale .12 } }
#declare Silver = texture { pigment { rgb .72 } finish { ambient .1 diffuse .35 specular .9 roughness .01 metallic reflection { .5 } } }
#declare Rnd = seed(7);
// ---------------- fish (head to the right, about 2 units long) ----------------
#macro Eye(X,Y,Z,R) union { sphere { <X,Y,-Z>, R pigment { rgb <.95,.92,.8> } } sphere { <X+R*.12,Y,-Z-R*.45>, R*.68 pigment { rgb .02 } finish { specular 1 roughness .01 } } } #end
#declare Neon = union {
  sphere_sweep { cubic_spline 7, <-1.3,0,0>,.03, <-.95,0,0>,.09, <-.5,0,0>,.22, <.1,.01,0>,.30, <.62,0,0>,.22, <.96,-.02,0>,.07, <1.2,-.02,0>,.02 scale <1,1,.55>
    pigment { gradient y color_map { [0 rgb <.9,.10,.05>] [.42 rgb <1,.05,.02>] [.47 rgb <.0,1.0,3.2>] [.56 rgb <.5,2.4,5>] [.66 rgb <0,.8,2.8>] [.70 rgb <.32,.28,.10>] [1 rgb <.20,.17,.05>] } scale .6 translate -.3 } finish { ambient .42 diffuse .6 specular .7 roughness .03 } normal { crackle .25 scale .09 } }
  triangle { <-.9,.05,0>, <-1.42,.36,0>, <-1.18,0,0> pigment { rgbt <.9,.5,.35,.35> } } triangle { <-.9,-.05,0>, <-1.42,-.36,0>, <-1.18,0,0> pigment { rgbt <.9,.5,.35,.35> } }
  triangle { <.12,.26,0>, <-.22,.52,0>, <-.24,.22,0> pigment { rgbt <.8,.7,.5,.4> } } triangle { <-.05,-.24,0>, <-.42,-.46,0>, <-.5,-.18,0> pigment { rgbt <.9,.5,.4,.4> } }
  Eye(.72,.05,.10,.085) }
#declare AngelPig = pigment { gradient x color_map { [0 rgb <.80,.74,.55>] [.12 rgb <.80,.74,.55>] [.13 rgb .06] [.24 rgb .06] [.25 rgb <.86,.80,.62>] [.44 rgb <.90,.85,.68>] [.45 rgb .05] [.58 rgb .05] [.59 rgb <.92,.88,.72>] [.80 rgb <.92,.88,.74>] [.81 rgb .08] [.88 rgb .08] [.89 rgb <.9,.84,.66>] [1 rgb <.9,.84,.66>] } scale 1.7 translate -.85 }
#declare Angelfish = union { sphere { 0,1 scale <.82,.62,.14> pigment { AngelPig } finish { ambient .3 specular .5 roughness .04 } normal { crackle .2 scale .1 } }
  triangle { <.25,.5,0>, <-.95,1.55,0>, <-.55,.25,0> pigment { AngelPig } finish { ambient .3 } } triangle { <.25,-.5,0>, <-1.0,-1.6,0>, <-.55,-.25,0> pigment { AngelPig } finish { ambient .3 } }
  triangle { <-.72,.12,0>, <-1.3,.42,0>, <-1.18,0,0> pigment { rgb <.8,.74,.55> } } triangle { <-.72,-.12,0>, <-1.3,-.42,0>, <-1.18,0,0> pigment { rgb <.8,.74,.55> } }
  cylinder { <.42,-.42,-.05>, <.12,-1.35,-.05>, .018 pigment { rgb <.9,.85,.7> } } cylinder { <.36,-.42,.05>, <-.08,-1.25,.05>, .018 pigment { rgb <.9,.85,.7> } } Eye(.55,.1,.10,.09) }
#declare Dwarf = union { sphere_sweep { cubic_spline 7, <-1.3,0,0>,.05, <-.9,0,0>,.13, <-.4,0,0>,.27, <.2,.01,0>,.33, <.68,.02,0>,.25, <.98,-.02,0>,.09, <1.2,-.02,0>,.02 scale <1,1,.5>
    pigment { gradient y color_map { [0 rgb <.95,.75,.25>] [.40 rgb <.85,.55,.15>] [.46 rgb .07] [.58 rgb .07] [.62 rgb <.45,.6,.5>] [1 rgb <.25,.45,.45>] } scale .66 translate -.33 } finish { ambient .3 specular .6 roughness .04 } normal { crackle .3 scale .1 } }
  prism { linear_spline 0,.02,7, <-.85,.08>,<-1.35,.34>,<-1.9,.02>,<-1.35,-.34>,<-.85,-.08>,<-1.2,0>,<-.85,.08> rotate -90*x pigment { gradient x color_map { [0 rgb <1,.35,.05>] [.5 rgb <1,.85,.2>] [1 rgb <.2,.5,.5>] } translate -1.9 } finish { ambient .35 } }
  prism { linear_spline 0,.02,6, <.42,.28>,<.1,.62>,<-.5,.62>,<-1.2,.44>,<-.75,.14>,<.42,.28> rotate -90*x pigment { gradient y color_map { [0 rgb <.3,.75,.75>] [.5 rgb <.95,.45,.08>] [1 rgb <1,.75,.15>] } scale .5 translate .15*y } finish { ambient .35 } }
  prism { linear_spline 0,.02,5, <.0,-.28>,<-.35,-.6>,<-1.05,-.42>,<-.72,-.12>,<.0,-.28> rotate -90*x pigment { rgb <1,.6,.12> } finish { ambient .35 } } triangle { <.35,-.28,-.05>, <.22,-.75,-.05>, <.0,-.3,-.05> pigment { rgb <1,.65,.15> } finish { ambient .4 } } Eye(.70,.08,.11,.09) }
#declare Cory = union { sphere_sweep { cubic_spline 7, <-1.2,0,0>,.04, <-.85,.02,0>,.11, <-.35,.06,0>,.27, <.2,.10,0>,.38, <.62,.04,0>,.32, <.92,-.10,0>,.14, <1.1,-.16,0>,.03 scale <1,1,.62>
    pigment { gradient y color_map { [0 rgb <.93,.88,.76>] [.70 rgb <.88,.82,.68>] [.73 rgb .06] [1 rgb .04] } scale .82 translate -.36 } finish { ambient .28 specular .7 roughness .03 } normal { gradient x .5 sine_wave scale .11 } }
  sphere { <.52,.25,0>, .19 scale <1,1,1.02> pigment { rgb <1,.42,.04> } finish { ambient .4 } } triangle { <.3,.42,0>, <-.05,.92,0>, <-.2,.38,0> pigment { rgb .05 } } triangle { <-.85,.08,0>, <-1.45,.42,0>, <-1.2,0,0> pigment { rgbt <.85,.8,.68,.2> } } triangle { <-.85,-.05,0>, <-1.45,-.36,0>, <-1.2,0,0> pigment { rgbt <.85,.8,.68,.2> } }
  box { <.60,-.18,-.24>,<.74,.26,.24> pigment { rgb .04 } } triangle { <.35,-.2,-.15>, <.05,-.5,-.2>, <.1,-.22,-.15> pigment { rgb <.9,.8,.6> } } cylinder { <.98,-.18,-.05>, <1.14,-.40,-.08>, .02 pigment { rgb <.9,.8,.6> } } Eye(.70,.10,.21,.075) }
// ---------------- specimens ----------------
#declare Leaf = union { object { LeafShape rotate -90*x } #declare I=0; #while (I<4) cylinder { <0,-.55+I*.36,-.06>, <.32,-.36+I*.36,-.06>, .018 } cylinder { <0,-.55+I*.36,-.06>, <-.32,-.36+I*.36,-.06>, .018 } #declare I=I+1; #end cylinder { <0,-1.05,-.05>, <0,.8,-.05>, .03 }
  texture { pigment { bozo color_map { [0 rgb <.95,.58,.22>] [1 rgb <.62,.32,.10>] } scale .3 } normal { wrinkles 1.1 scale .5 } finish { ambient .22 specular .25 } } }
#declare Cone = union { #declare I=0; #while (I<70) #declare T=I/70; #declare R=.36*sin(3.14*(T*.86+.1)); sphere { 0,.1 scale <1,.42,1> rotate -25*x translate <0,T*1.1-.55,-R> rotate I*137.5*y } #declare I=I+1; #end sphere { 0,.33 scale <1,1.55,1> } texture { pigment { rgb <.26,.13,.05> } finish { ambient .15 specular .3 } } }
#declare Camera_ = union { difference { sphere { 0,.82 } cylinder { <0,0,-1>,<0,0,-.62>,.44 } pigment { rgb <.92,.92,.88> } finish { ambient .2 specular .9 roughness .01 reflection .06 } } cylinder { <0,0,-.72>,<0,0,-.4>,.42 pigment { rgb .05 } } torus { .30,.05 rotate 90*x translate -.74*z pigment { rgb .25 } finish { specular 1 } } sphere { <0,0,-.52>,.28 pigment { rgb <.03,.08,.22> } finish { specular 1 roughness .004 reflection .25 } } sphere { <.42,.42,-.55>,.055 pigment { rgb <.1,1,.1> } finish { ambient 1 } } cylinder { <0,-.7,0>,<0,-1.1,0>,.07 pigment { rgb .1 } } }
#declare Calculator = union { box { <-.62,-.9,-.09>,<.62,.9,.09> pigment { rgb <.16,.20,.22> } finish { specular .5 } } box { <-.5,.42,-.12>,<.5,.76,0> pigment { rgb <.62,.72,.55> } finish { ambient .5 } } text { ttf "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf" "126" .05,0 scale .36 translate <-.18,.48,-.14> pigment { rgb 0 } }
  #declare I=0; #while (I<16) box { <-.09,-.075,-.05>,<.09,.075,.05> translate <-.37+mod(I,4)*.25,.22-floor(I/4)*.25,-.12> #if (I=3) pigment { rgb <.95,.2,.05> } #else pigment { rgb <.92,.9,.84> } #end finish { ambient .3 specular .4 } } #declare I=I+1; #end }
#declare Book = union { box { <-1,-.62,0>,<0,.62,.12> rotate -14*y pigment { rgb <.96,.92,.78> } finish { ambient .35 } } box { <0,-.62,0>,<1,.62,.12> rotate 14*y pigment { rgb <.96,.92,.78> } finish { ambient .35 } } #declare I=0; #while (I<5) box { <-.86,.36-I*.2,-.02>,<-.18-mod(I,2)*.2,.40-I*.2,.02> rotate -14*y pigment { rgb <.12,.14,.4> } } box { <.18,.36-I*.2,-.02>,<.8-mod(I,3)*.14,.40-I*.2,.02> rotate 14*y pigment { rgb <.12,.14,.4> } } #declare I=I+1; #end
  union { cylinder { <0,-.55,0>,<0,.75,0>,.075 pigment { rgb <.8,.08,.05> } finish { specular .9 roughness .02 } } cone { <0,-.55,0>,.075,<0,-.78,0>,.01 pigment { rgb <.9,.75,.5> } } rotate <0,0,-38> translate <.62,.15,-.42> } }
#declare Ogn = difference { torus { .36,.10 scale <1.35,1,1> } plane { y,-5 } }
#declare Chain = union { #declare I=0; #while (I<4) torus { .33,.095 rotate 90*x scale <1.3,1,1> rotate <28*pow(-1,I)*2.1,0,0> rotate 14*pow(-1,I)*z translate <-.95+I*.62,.12*pow(-1,I),0> } #declare I=I+1; #end texture { Silver } }
