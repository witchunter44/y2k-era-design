/* crisp.js: keeps 1 design pixel equal to a whole number of screen pixels.
   Without it, bitmap fonts and GIFs blur at 125% or 150% display scaling.
   Put it in <head>. In CSS, compute window height as calc(100dvh / var(--z,1)). */
(function(){
  var d=document.documentElement,last=0;
  function fit(){var g=window.devicePixelRatio||1;if(Math.abs(g-last)<.001)return;last=g;var k=Math.max(1,Math.round(g)),z=Math.ceil(k/g*1e5+1)/1e5; /* a hair upwards: type size is cut to 1/64 px, so 10.999 would give a blurred 10.98 */
    if(k===g)z=1;d.style.zoom=z===1?'':z;d.style.setProperty('--z',z);d.setAttribute('data-density',k)}
  fit();addEventListener('resize',function(){fit();window.snapText&&snapText()});
  /* The browser lays out text to a fraction of a pixel (centring, column widths) and a bitmap font cannot stand that.
     snapText() shifts every block with such type by the missing fraction. Call it again after changing content, section or type size. */
  window.snapText=function(root){var z=parseFloat(d.style.getPropertyValue('--z'))||1,g=window.devicePixelRatio||1,r=document.createRange();
    [].forEach.call((root||document.body).querySelectorAll('table'),function(t){   /* columns with whole-pixel widths */
      if(t._dt){t._dt.forEach(function(p){p[0].style.width=p[1]});t.style.tableLayout='';t._dt=null}
      var w=t.rows[0];if(!w||getComputedStyle(w).display!=='table-row'||!t.offsetWidth)return;var c=[].slice.call(w.cells),sz=c.map(function(k){return k.getBoundingClientRect().width/z}),b=getComputedStyle(w.cells[0]).boxSizing==='border-box';if(!b)return;
      t._dt=c.map(function(k){return [k,k.style.width]});c.forEach(function(k,i){if(i<c.length-1)k.style.width=Math.ceil(sz[i]-.01)+'px'});t.style.tableLayout='fixed'});
    [].forEach.call((root||document.body).querySelectorAll('*'),function(e){
      if(e._ds){for(var i in e._ds)e.style[i]=e._ds[i];e._ds=null}
      var t=null,n;for(n=e.firstChild;n;n=n.nextSibling)if(n.nodeType===3&&n.data.trim()||n.nodeType===1&&n.firstChild&&n.firstChild.nodeType===3&&getComputedStyle(n).display==='inline'){t=n;break}
      if(!t||e.closest('.ticker'))return;var c=getComputedStyle(e);if(!/^"?(Crisp|Silkscreen)/.test(c.fontFamily)||c.display==='inline')return;
      r.selectNodeContents(t);var q=r.getClientRects()[0];if(!q||!q.width)return;
      var zz=e.currentCSSZoom||z,x=(Math.round(q.left*g)/g-q.left)/zz,y=(Math.round(q.top*g)/g-q.top)/zz;if(Math.abs(x)<.02&&Math.abs(y)<.02)return;
      /* The text moves at the expense of the opposite padding: the element keeps its size and the neighbours stay put. */
      var P=[c.paddingLeft,c.paddingRight,c.paddingTop,c.paddingBottom].map(parseFloat),st=e.style;
      if(P[0]+x>=0&&P[1]-x>=0&&P[2]+y>=0&&P[3]-y>=0){e._ds={paddingLeft:st.paddingLeft,paddingRight:st.paddingRight,paddingTop:st.paddingTop,paddingBottom:st.paddingBottom};st.paddingLeft=P[0]+x+'px';st.paddingRight=P[1]-x+'px';st.paddingTop=P[2]+y+'px';st.paddingBottom=P[3]-y+'px'}
      else if(c.position==='static'||c.position==='relative'){e._ds={left:st.left,top:st.top,position:st.position};st.position='relative';st.left=x+'px';st.top=y+'px'}})};
  /* Marquee: .ticker > span moves by whole 2 px steps, like in old browsers. */
  function marquee(){if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;[].forEach.call(document.querySelectorAll('.ticker>span'),function(e){var x=null;setInterval(function(){var w=e.parentNode.clientWidth;if(!w)return;if(x===null||x<-e.offsetWidth)x=w;x-=2;e.style.left=x+'px'},50)})}
  addEventListener('load',function(){(document.fonts?document.fonts.ready:Promise.resolve()).then(function(){snapText()});marquee()});
})();
