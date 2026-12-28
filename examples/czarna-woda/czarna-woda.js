(function(){
var $=function(s){return document.querySelector(s)},$$=function(s){return [].slice.call(document.querySelectorAll(s))};
var mem={get:function(k,d){try{var v=localStorage.getItem('cw_'+k);return v===null?d:JSON.parse(v)}catch(e){return d}},set:function(k,v){try{localStorage.setItem('cw_'+k,JSON.stringify(v))}catch(e){}}};
var spokoj=matchMedia('(prefers-reduced-motion:reduce)').matches;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function liczba(s){return parseFloat(String(s).replace(',','.'))}
function komunikat(t){$('#dm').textContent=t;var d=$('#dlg');d.showModal&&d.showModal();dosun()} $('#dok').onclick=function(){$('#dlg').close()};

/* słoiki */
var D=['start','ryby','liscie','kamera','kalkulator','ksiega','linki'],N=['Start','Ryby','Liście','Kamera','Kalkulator','Księga','Linki'];
var lewa=$('.lewa');
lewa.innerHTML=D.map(function(d,i){return '<a class="sl'+i+'" href="#'+d+'"><i>'+N[i]+'</i></a>'}).join('');
function pokaz(){var h=(location.hash||'#start').slice(1);if(D.indexOf(h)<0&&h!=='brak')h='start';
  $$('main section').forEach(function(s){s.hidden=s.id!==h});
  $$('.lewa a').forEach(function(a,i){D[i]===h?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')});
  $('main').scrollTop=0;if(innerWidth<=640&&location.hash&&pokaz.raz)$('main').scrollIntoView();pokaz.raz=1;document.title='CZARNA WODA - '+(h==='brak'?'nie ma takiej strony':N[D.indexOf(h)]);dosun();zdjecie()}
addEventListener('hashchange',pokaz);
function dosun(){window.dosunTekst&&dosunTekst()}

/* wodomierz gości: pięć czarnych bębenków i jeden czerwony */
var ile=mem.get('licznik',4820);
function bebny(n){var c=('000000'+n).slice(-6);$$('.miernik').forEach(function(m){
  m.innerHTML='<span class="licznik">'+c.split('').map(function(x,i){return '<i class="'+(i===5?'cz':'cy')+'" style="background-position:'+(-15*x)+'px 0"></i>'}).join('')+'</span><b></b>';m.setAttribute('aria-label','Wodomierz: '+n+' gości od 7 lutego 1999')})}
bebny(ile);setTimeout(function(){ile++;mem.set('licznik',ile);bebny(ile)},spokoj?0:1100);

/* rozmiar liter, wersja bez ramek */
function litery(p){document.documentElement.setAttribute('data-lit',p);$$('[data-p]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.p==p)});mem.set('lit',p);window.dosunTekst&&dosunTekst()}
$$('[data-p]').forEach(function(b){b.onclick=function(){litery(b.dataset.p)}});var p0=mem.get('lit',innerWidth<=640||(parseFloat(document.documentElement.style.zoom)||1)<.9?13:11);litery(p0);
function ramki(b){document.body.classList.toggle('bez',b);$('#bezr').textContent=b?'Wersja z ramkami':'Wersja bez ramek';mem.set('bez',b)} $('#bezr').onclick=function(){ramki(!document.body.classList.contains('bez'))};if(mem.get('bez',false))ramki(true);

/* ryby */
var R=[['r_neon','Neon czerwony','Paracheirodon axelrodi','5 cm',4.5,6.5,24,28,'Tylko w stadzie, od dziesięciu sztuk. W jasnym akwarium blednie, w czarnej wodzie świeci jak szyld.'],
['r_skalar','Skalar, żaglowiec','Pterophyllum scalare','15 cm',5.5,7,24,28,'Zbiornik wysoki na co najmniej 50 cm. Dorosły zjada neony, u mnie zniknęły trzy, zanim to zrozumiałem.'],
['r_agassiz','Pielęgniczka Agassiza','Apistogramma agassizii','8 cm',5,6.5,24,28,'Jeden samiec na dwie, trzy samice. Każda potrzebuje własnej groty, najlepiej z łupiny kokosa.'],
['r_kirysek','Kirysek Adolfa','Corydoras adolfoi','5 cm',5.5,7,22,26,'Drobny piasek, bo na żwirze ściera wąsy. Nie lubi upałów, latem uchylam mu pokrywę.']];
function f(x){return String(x).replace('.',',')}
function ryby(ph,t){$('#tr').innerHTML=R.map(function(r){var w='';if(ph!==undefined){var a=ph>=r[4]&&ph<=r[5],b=t>=r[6]&&t<=r[7];w='<br>'+(a&&b?'<span class="tak">Pasuje do Twojej wody.</span>':'<span class="nie">Nie pasuje: '+(a?'':ph<r[4]?'za kwaśno':'za mało kwaśno')+(!a&&!b?', ':'')+(b?'':t<r[6]?'za zimno':'za ciepło')+'.</span>')}
  return '<tr><td><img class="fot" width="110" height="84" src="a/'+r[0]+'.jpg" alt="'+r[1]+', rysunek"></td><td><b>'+r[1]+'</b><br><i>'+r[2]+'</i><br>'+r[8]+w+'</td><td class="m" data-l="do">'+r[3]+'</td><td class="nr" data-l="pH">'+f(r[4])+' - '+f(r[5])+'</td><td class="nr" data-l="temp.">'+r[6]+'-'+r[7]+' &deg;C</td></tr>'}).join('');}
ryby();$('#fr').onsubmit=function(e){e.preventDefault();var p=liczba($('#ph').value),t=liczba($('#tc').value);if(!(p>0&&p<14)||!(t>0&&t<45))return komunikat('Wpisz pH od 0 do 14 i temperaturę w stopniach, na przykład 6,5 i 26.');ryby(p,t);dosun()};

/* kalkulator */
function policz(e){if(e)e.preventDefault();var a=liczba($('#ka').value),b=liczba($('#kb').value),c=liczba($('#kc').value),d=liczba($('#kd').value);
  if(!(a>0&&b>0&&c>0&&d>=0)||c-d-5<=0){if(e)komunikat('Coś się nie zgadza. Sprawdź, czy wszystkie wymiary są liczbami i czy zbiornik jest wyższy niż piasek z zapasem 5 cm.');return}
  var br=a*b*c/1000,n=a*b*(c-d-5)/1000,s=Math.max(1,Math.round(n/10));$('#kw').textContent=Math.round(n)+' L wody';$('#ko').textContent='Sklep napisze '+Math.round(br)+' litrów. Sama woda waży około '+Math.round(n)+' kg, więc sprawdź szafkę. Szyszek olchy: '+s+'.';dosun()}
$('#fk').onsubmit=policz;policz();

/* księga */
var W=[['Paweł','Bełchatów','16.10.1999','Oddaj kamerę! :-) Żartuję, trzymaj do świąt. Te neony naprawdę tak świecą czy podkręciłeś kolory?'],['Anka','Krosno','9.10.1999','Zrobiłam wodę według przepisu i mój mąż myślał, że wylałam herbatę do akwarium. Bojownik zachwycony.'],['mgr inż. Stanisław W.','Poznań','2.10.1999','Szanowny Panie Tomaszu, w tabeli o twardości zgadza się wszystko. Proszę tylko dopisać, że deszczówka z miasta się nie nadaje.'],['Kudłaty','Sieradz','28.08.1999','Stary, przyjdź w końcu na próbę zamiast gotować korzenie w wannie']];
function wpisy(){$('#wp').innerHTML=mem.get('wpisy',[]).concat(W).map(function(w){return '<div class="wpis"><b>'+esc(w[0])+'</b>'+(w[1]?' ('+esc(w[1])+')':'')+', '+esc(w[2])+'<p>'+esc(w[3])+'</p></div>'}).join('')} wpisy();
$('#fg').onsubmit=function(e){e.preventDefault();var i=$('#gi').value.trim(),t=$('#gt').value.trim();if(!i||!t)return komunikat('Wpisz imię i choć jedno zdanie, inaczej Księga nie przyjmie wpisu.');mem.set('wpisy',[[i,$('#gm').value.trim(),'17.10.1999',t]].concat(mem.get('wpisy',[])).slice(0,30));if(!mem.get('wpisy',[]).length)W.unshift([i,$('#gm').value.trim(),'17.10.1999',t]);wpisy();e.target.reset();dosun()};
$$('[data-ring]').forEach(function(b){b.onclick=function(){location.hash='brak'}});

/* kamera: 160x120, szum, bloki 8x8, obraz spływa z góry na dół jak przez modem */
var lampa=null,A=document.createElement('canvas');A.width=160;A.height=120;var x=A.getContext('2d',{willReadFrequently:true}),law={x:70,y:60,d:1};
function noc(){var h=new Date().getHours();return lampa===null?(h<8||h>=22):!lampa}
var O={};['dzien','noc','p0','p1','p2'].forEach(function(n){O[n]=new Image();O[n].src=PLYTKI[n]});
function duch(n,px,py,d,s,noca){var i=O[n];x.save();x.translate(px,py);x.scale(d*s,s);if(noca)x.filter='brightness(.38) saturate(.5)';x.drawImage(i,-i.width/2,-i.height/2);x.restore()}
function r(a,b){return a+Math.random()*(b-a)}
function maluj(){var n=noc(),i;x.globalAlpha=1;x.filter='none';x.drawImage(n?O.noc:O.dzien,0,0);
  law.x=Math.max(38,Math.min(118,law.x+r(-34,34)));law.y=Math.max(22,Math.min(74,law.y+r(-18,18)));if(Math.random()<.35)law.d*=-1;
  if(Math.random()<.8)duch('p1',r(40,120),r(36,60),Math.random()<.5?1:-1,r(.62,.8),n);
  for(i=0;i<14;i++)duch('p0',law.x+r(-36,36),law.y+r(-18,18),Math.random()<.88?law.d:-law.d,r(.42,.72),n);
  for(i=0;i<3;i++)duch('p2',r(16,146),r(88,104),Math.random()<.5?1:-1,r(.5,.7),n);
  var I=x.getImageData(0,0,160,120),d=I.data,sz=n?22:13;
  for(var by=0;by<120;by+=8)for(var bx=0;bx<160;bx+=8){var R=0,B=0,Y=0,yy,xx,k;for(yy=by;yy<by+8;yy++)for(xx=bx;xx<bx+8;xx++){k=(yy*160+xx)*4;var l=.3*d[k]+.59*d[k+1]+.11*d[k+2];R+=d[k]-l;B+=d[k+2]-l}R/=64;B/=64;
    for(yy=by;yy<by+8;yy++)for(xx=bx;xx<bx+8;xx++){k=(yy*160+xx)*4;Y=.3*d[k]+.59*d[k+1]+.11*d[k+2];var cr=.45*(d[k]-Y)+.55*R,cb=.45*(d[k+2]-Y)+.55*B,z=(Math.random()-.5)*sz;Y=Math.round((Y+z)/6)*6;d[k]=Y+cr;d[k+2]=Y+cb;d[k+1]=(Y-.3*(Y+cr)-.11*(Y+cb))/.59}}
  x.putImageData(I,0,0)}
var zeg;function zdjecie(){clearTimeout(zeg);maluj();var t=new Date(),c='17.10.1999  '+[t.getHours(),t.getMinutes(),t.getSeconds()].map(function(v){return ('0'+v).slice(-2)}).join(':');
  $$('[data-kam]').forEach(function(K){if(!K.offsetParent)return;var y=K.getContext('2d'),s=K.width/160,k=0,H=120/8;clearInterval(K._z);function pas(){y.imageSmoothingEnabled=false;y.drawImage(A,0,k*8,160,8,0,k*8*s,K.width,8*s+.5);k++;if(k>=H){clearInterval(K._z);y.font=8*s+'px "Silkscreen PL",monospace';y.fillStyle='#000';y.fillText(c,5*s,115*s);y.fillStyle='#ffee00';y.fillText(c,4*s,114*s);return 1}}
    if(spokoj){while(!pas());}else K._z=setInterval(pas,70)});
  $('#lampa').textContent=noc()?'Zapal światło':'Zgaś światło';$('#kst').textContent=noc()?'Noc, lampa zgaszona':'Dzień, lampa świeci';zeg=setTimeout(zdjecie,10000)}
$('#odsw').onclick=zdjecie;$('#lampa').onclick=function(){lampa=noc();zdjecie()};
function start(){pokaz();window.dosunTekst&&dosunTekst()}
Promise.all([document.fonts&&document.fonts.load?document.fonts.load('8px "Silkscreen PL"'):0].concat(Object.keys(O).map(function(k){return O[k].decode().catch(function(){})}))).then(start,start);
})();
