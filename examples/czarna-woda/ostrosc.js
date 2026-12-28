/* ostrosc.js: pilnuje, żeby 1 piksel projektu był całą liczbą pikseli ekranu.
   Bez tego fonty bitmapowe i GIF-y rozmywają się przy skalowaniu systemu 125% lub 150%.
   Wstaw w <head>. W CSS wysokość okna licz jako calc(100dvh / var(--z,1)). */
(function(){
  var d=document.documentElement,ost=0;
  function ustaw(){var g=window.devicePixelRatio||1;if(Math.abs(g-ost)<.001)return;ost=g;var k=Math.max(1,Math.round(g)),z=Math.ceil(k/g*1e5+1)/1e5; /* odrobinę w górę: rozmiar pisma jest ucinany do 1/64 px, 10,999 dałoby rozmyte 10,98 */
    if(k===g)z=1;d.style.zoom=z===1?'':z;d.style.setProperty('--z',z);d.setAttribute('data-gestosc',k)}
  ustaw();addEventListener('resize',function(){ustaw();window.dosunTekst&&dosunTekst()});
  /* Przeglądarka układa tekst z dokładnością do ułamka piksela (środkowanie, szerokości kolumn), a font bitmapowy tego nie znosi.
     dosunTekst() przesuwa każdy blok z takim pismem o brakujący ułamek. Wywołaj ponownie po zmianie treści, działu lub rozmiaru liter. */
  window.dosunTekst=function(gdzie){var z=parseFloat(d.style.getPropertyValue('--z'))||1,g=window.devicePixelRatio||1,r=document.createRange();
    [].forEach.call((gdzie||document.body).querySelectorAll('table'),function(t){   /* kolumny o całkowitej szerokości */
      if(t._dt){t._dt.forEach(function(p){p[0].style.width=p[1]});t.style.tableLayout='';t._dt=null}
      var w=t.rows[0];if(!w||getComputedStyle(w).display!=='table-row'||!t.offsetWidth)return;var c=[].slice.call(w.cells),sz=c.map(function(k){return k.getBoundingClientRect().width/z}),b=getComputedStyle(w.cells[0]).boxSizing==='border-box';if(!b)return;
      t._dt=c.map(function(k){return [k,k.style.width]});c.forEach(function(k,i){if(i<c.length-1)k.style.width=Math.ceil(sz[i]-.01)+'px'});t.style.tableLayout='fixed'});
    [].forEach.call((gdzie||document.body).querySelectorAll('*'),function(e){
      if(e._ds){for(var i in e._ds)e.style[i]=e._ds[i];e._ds=null}
      var t=null,n;for(n=e.firstChild;n;n=n.nextSibling)if(n.nodeType===3&&n.data.trim()||n.nodeType===1&&n.firstChild&&n.firstChild.nodeType===3&&getComputedStyle(n).display==='inline'){t=n;break}
      if(!t||e.closest('.przew'))return;var c=getComputedStyle(e);if(!/^"?(Ostry|Silkscreen)/.test(c.fontFamily)||c.display==='inline')return;
      r.selectNodeContents(t);var q=r.getClientRects()[0];if(!q||!q.width)return;
      var zz=e.currentCSSZoom||z,x=(Math.round(q.left*g)/g-q.left)/zz,y=(Math.round(q.top*g)/g-q.top)/zz;if(Math.abs(x)<.02&&Math.abs(y)<.02)return;
      /* Tekst przesuwa się kosztem przeciwległego marginesu wewnętrznego: rozmiar elementu i sąsiedzi zostają na miejscu. */
      var P=[c.paddingLeft,c.paddingRight,c.paddingTop,c.paddingBottom].map(parseFloat),st=e.style;
      if(P[0]+x>=0&&P[1]-x>=0&&P[2]+y>=0&&P[3]-y>=0){e._ds={paddingLeft:st.paddingLeft,paddingRight:st.paddingRight,paddingTop:st.paddingTop,paddingBottom:st.paddingBottom};st.paddingLeft=P[0]+x+'px';st.paddingRight=P[1]-x+'px';st.paddingTop=P[2]+y+'px';st.paddingBottom=P[3]-y+'px'}
      else if(c.position==='static'||c.position==='relative'){e._ds={left:st.left,top:st.top,position:st.position};st.position='relative';st.left=x+'px';st.top=y+'px'}})};
  /* Marquee: .przew > span przesuwa się o całe 2 px, jak w starych przeglądarkach. */
  function marquee(){if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;[].forEach.call(document.querySelectorAll('.przew>span'),function(e){var x=null;setInterval(function(){var w=e.parentNode.clientWidth;if(!w)return;if(x===null||x<-e.offsetWidth)x=w;x-=2;e.style.left=x+'px'},50)})}
  addEventListener('load',function(){(document.fonts?document.fonts.ready:Promise.resolve()).then(function(){dosunTekst()});marquee()});
})();
