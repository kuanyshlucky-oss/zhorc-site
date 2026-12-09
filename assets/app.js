(function(){
  var root=document.documentElement;
  try{ if(localStorage.getItem('a11y')==='1') root.classList.add('a11y'); }catch(e){}
  document.addEventListener('click',function(e){
    var b=e.target.closest('[data-a11y]');
    if(b){ var on=root.classList.toggle('a11y'); try{localStorage.setItem('a11y',on?'1':'0');}catch(err){} b.setAttribute('aria-pressed',on?'true':'false'); }
    var m=e.target.closest('[data-burger]');
    if(m){ var menu=document.getElementById('menu'); var open=menu.classList.toggle('open'); m.setAttribute('aria-expanded',open?'true':'false'); }
  });
})();
/* Счётчики: плавно считают до значения, когда блок появляется на экране */
(function(){
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var nums=document.querySelectorAll('[data-count]');
  if(!nums.length||!('IntersectionObserver' in window))return;
  document.documentElement.classList.add('js');
  function fmt(n,plain){return plain?String(n):String(n).replace(/\B(?=(\d{3})+(?!\d))/g,' ');}
  function run(el){
    var to=+el.dataset.count,from=+(el.dataset.from||0),plain=el.dataset.plain==='1',dur=1800,t0=null;
    if(reduce){el.textContent=fmt(to,plain);return;}
    function step(t){t0=t0||t;var k=Math.min((t-t0)/dur,1),e=k===1?1:1-Math.pow(2,-10*k);
      el.textContent=fmt(Math.round(from+(to-from)*e),plain);if(k<1)requestAnimationFrame(step);}
    el.textContent=fmt(from,plain);requestAnimationFrame(step);
  }
  var io=new IntersectionObserver(function(es){es.forEach(function(en){if(!en.isIntersecting)return;
    var st=en.target;st.classList.add('in');var b=st.querySelector('[data-count]');if(b)setTimeout(function(){run(b)},120);io.unobserve(st);});},{threshold:.4});
  document.querySelectorAll('.stat').forEach(function(s){io.observe(s)});
})();
/* Карусель «Полезные ссылки»: кнопки, точки, автопрокрутка (пауза при наведении) */
(function(){
  var car=document.getElementById('car');if(!car)return;
  var items=car.children,dots=document.querySelector('.car-dots'),reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function step(){return items[0].getBoundingClientRect().width+20;}
  function pages(){return Math.max(1,Math.round((car.scrollWidth-car.clientWidth)/step())+1);}
  function idx(){return Math.round(car.scrollLeft/step());}
  function drawDots(){var n=pages(),h='';for(var i=0;i<n;i++)h+='<i'+(i===idx()?' class="on"':'')+'></i>';dots.innerHTML=h;}
  function go(d){var max=car.scrollWidth-car.clientWidth;
    if(d>0&&car.scrollLeft>=max-4)car.scrollTo({left:0});else if(d<0&&car.scrollLeft<=4)car.scrollTo({left:max});
    else car.scrollBy({left:d*step()});}
  document.querySelectorAll('[data-car]').forEach(function(b){b.addEventListener('click',function(){go(+b.dataset.car);});});
  car.addEventListener('scroll',function(){clearTimeout(car._t);car._t=setTimeout(drawDots,80);});
  window.addEventListener('resize',drawDots);drawDots();
  if(reduce)return;
  var paused=false;['mouseenter','focusin','touchstart'].forEach(function(e){car.addEventListener(e,function(){paused=true;});});
  ['mouseleave','focusout'].forEach(function(e){car.addEventListener(e,function(){paused=false;});});
  setInterval(function(){if(!paused&&!document.hidden)go(1);},3500);
})();
/* person modal */
(function(){
  var dlg=document.querySelector('.pmodal'); if(!dlg) return;
  var body=dlg.querySelector('.pm-body'), last=null;
  function open(card){
    var tpl=card.querySelector('template'); if(!tpl) return;
    body.innerHTML=tpl.innerHTML; body.scrollTop=0; last=card;
    if(dlg.showModal) dlg.showModal(); else dlg.setAttribute('open','');
    document.body.classList.add('pm-lock');
  }
  function close(){ if(dlg.close) dlg.close(); else dlg.removeAttribute('open'); }
  dlg.addEventListener('close',function(){ document.body.classList.remove('pm-lock'); if(last) last.focus(); });
  dlg.querySelector('.pm-close').addEventListener('click',close);
  dlg.addEventListener('click',function(e){ if(e.target===dlg) close(); });
  document.addEventListener('click',function(e){ var c=e.target.closest('[data-person]'); if(c) open(c); });
  document.addEventListener('keydown',function(e){ var c=e.target.closest&&e.target.closest('[data-person]'); if(c&&(e.key==='Enter'||e.key===' ')){ e.preventDefault(); open(c); } });
})();
/* reveal on scroll + lightbox */
(function(){
  var els=document.querySelectorAll('.rv');
  if(els.length&&'IntersectionObserver' in window){
    document.documentElement.classList.add('js');
    var io=new IntersectionObserver(function(es){es.forEach(function(en){if(!en.isIntersecting)return;var el=en.target;el.classList.add('in');
      el.querySelectorAll('[data-count]').forEach(function(b){var to=+b.dataset.count,t0=null;function f(n){return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,' ');}
        function st(t){t0=t0||t;var k=Math.min((t-t0)/1400,1),e=k===1?1:1-Math.pow(2,-10*k);b.textContent=f(Math.round(to*e));if(k<1)requestAnimationFrame(st);}requestAnimationFrame(st);});
      io.unobserve(el);});},{threshold:.2});
    els.forEach(function(e,i){e.style.transitionDelay=(e.parentNode.children.length>1?Array.prototype.indexOf.call(e.parentNode.children,e)%4*90:0)+'ms';io.observe(e);});
  }
  var lb=document.querySelector('.lb');if(!lb)return;var im=lb.querySelector('img');
  document.addEventListener('click',function(e){var a=e.target.closest('[data-lb]');if(!a)return;e.preventDefault();im.src=a.getAttribute('href');im.alt=(a.querySelector('img')||{}).alt||'';lb.showModal?lb.showModal():lb.setAttribute('open','');});
  lb.addEventListener('click',function(e){if(e.target===lb||e.target.closest('.pm-close'))lb.close();});
})();
/* прейскурант: умный поиск — опечатки, раскладка, синонимы, подсветка */
(function(){
  var q=document.querySelector('[data-pr-q]');if(!q)return;
  var secs=document.querySelectorAll('.pr-sec'),chips=document.querySelectorAll('.pr-chip'),none=document.querySelector('.pr-none'),cnt=document.querySelector('.pr-found'),cat='';
  var KZ={'ә':'а','і':'и','ң':'н','ғ':'г','ү':'у','ұ':'у','қ':'к','ө':'о','һ':'х','ё':'е','й':'и'};
  function norm(s){return s.toLowerCase().replace(/[әіңғүұқөһёй]/g,function(c){return KZ[c];}).replace(/[«»"()\-–—,.:;!?]/g,' ').replace(/\s+/g,' ').trim();}
  var EN="qwertyuiop[]asdfghjkl;'zxcvbnm,.`",RU="йцукенгшщзхъфывапролджэячсмитьбюё";
  function layout(s){var o='';for(var i=0;i<s.length;i++){var k=EN.indexOf(s[i]);o+=k>-1?RU[k]:s[i];}return o;}
  var SYN={
    'укол':'инъекц','уколы':'инъекц','инекц':'инъекц','капельниц':'капельн','систем':'капельн',
    'лфк':'кинезотерап','едш':'кинезотерап','физкультур':'кинезотерап','гимнастик':'кинезотерап',
    'иглы':'акупунктур','иглоукалыв':'акупунктур','игла':'акупунктур','ине':'акупунктур',
    'соль':'галотерап','соляная':'галотерап','солевая':'галотерап','тұз':'галотерап','туз':'галотерап','пещер':'галотерап',
    'спина':'позвоночн','спины':'позвоночн','омыртк':'омыртк','поясниц':'пояснич','шея':'ше','шеи':'ше',
    'нога':'нижн','ноги':'нижн','ног':'нижн','аяк':'аяк','колено':'коленн','колени':'коленн','рука':'верхн','руки':'верхн','руку':'верхн',
    'стопа':'стоп','ступн':'стоп','голова':'голов','головы':'голов','живот':'брюшн','пресс':'брюшн','плечо':'плечев','плечи':'плечев','локоть':'локтев','кисть':'кист',
    'ребенок':'дет','ребенка':'дет','детский':'дет','малыш':'дет','бала':'бала','балалар':'бала',
    'врач':'консультац','доктор':'консультац','прием':'консультац','кенес':'кенес','дарiгер':'дариге',
    'речь':'логопед','логопед':'логопед','дефектолог':'логопед','психотерап':'психолог',
    'душ':'душ','ванна':'ванн','ванны':'ванн','вода':'душ','бассейн':'подводн',
    'кислород':'кислород','коктель':'коктейл','ингалятор':'ингаляц',
    'магнит':'магнит','лазер':'лазер','ток':'ток','токи':'ток','электро':'электр','узи':'ультразвук','увч':'увч',
    'тренажер':'механотерап','тренажеры':'механотерап',
    'питание':'питан','еда':'питан','кушать':'питан','завтрак':'завтрак','обед':'обед','ужин':'ужин',
    'проживан':'проживан','жилье':'проживан','койка':'койк','сопровожд':'сопровожд','мама':'сопровожд','мать':'сопровожд','уход':'сопровожд',
    'парафин':'парафин','грязь':'парафин','озокерит':'парафин',
    'массаж':'массаж','масаж':'массаж','масса':'массаж'
  };
  function lev(a,b,max){if(Math.abs(a.length-b.length)>max)return max+1;var p=[],i,j;for(j=0;j<=b.length;j++)p[j]=j;
    for(i=1;i<=a.length;i++){var c=[i],m=i;for(j=1;j<=b.length;j++){c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));if(c[j]<m)m=c[j];}if(m>max)return max+1;p=c;}return p[b.length];}
  var FUZZY=false;
  function tokMatch(t,words){
    var alts=[t];if(SYN[t])alts.push(SYN[t]);
    for(var k in SYN){if(k.length>=4&&t.indexOf(k)===0&&t.length-k.length<=2&&alts.indexOf(SYN[k])<0)alts.push(SYN[k]);}
    var hit=[];
    words.forEach(function(w,wi){
      for(var i=0;i<alts.length;i++){var a=alts[i];if(w.indexOf(a)===0||(a.length>=4&&w.indexOf(a)>-1)){hit.push(wi);return;}}
      if(FUZZY&&t.length>=4&&w.length>=4){var tol=t.length>=7?2:1;
        if(lev(t,w.slice(0,t.length),tol)<=tol||lev(t,w.slice(0,t.length+1),tol)<=tol||lev(t,w,tol)<=tol)hit.push(wi);}
    });
    return hit;
  }
  var rows=[];
  document.querySelectorAll('.pr-row').forEach(function(r){var n=r.querySelector('.pr-name');r._orig=n.textContent;r._n=n;
    r._words=norm(r.dataset.q).split(' ');r._shown=norm(n.textContent).split(' ');rows.push(r);});
  function esc(s){return s.replace(/[&<>]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c];});}
  function highlight(r,toks){
    var parts=r._orig.split(/(\s+)/),out='';
    parts.forEach(function(p){var w=norm(p);if(w&&toks.some(function(t){return tokMatch(t,[w]).length;}))out+='<mark class="pr-hl">'+esc(p)+'</mark>';else out+=esc(p);});
    r._n.innerHTML=out;
  }
  function match(r,toks){return toks.every(function(t){return tokMatch(t,r._words).length>0;});}
  function run(v){
    var toks=norm(v).split(' ').filter(function(x){return x.length>0;}),n=0;
    rows.forEach(function(r){var sec=r.closest('.pr-sec'),okCat=!cat||sec.dataset.cat===cat,m=okCat&&(!toks.length||match(r,toks));
      r.hidden=!m;if(m){n++;if(toks.length)highlight(r,toks);else r._n.textContent=r._orig;}else r._n.textContent=r._orig;});
    return n;
  }
  function apply(){
    var v=q.value.trim();FUZZY=false;var n=run(v);
    if(!n&&v){FUZZY=true;n=run(v);}
    if(!n&&v&&/[a-z\[\];',.`]/i.test(v)){var alt=layout(v.toLowerCase());FUZZY=false;n=run(alt);if(!n){FUZZY=true;n=run(alt);}if(n&&cnt)cnt.dataset.alt=alt;}
    else if(cnt)delete cnt.dataset.alt;
    secs.forEach(function(s){s.hidden=!s.querySelector('.pr-row:not([hidden])');});
    none.hidden=n>0;
    if(cnt){cnt.hidden=!v;cnt.textContent=v?(cnt.dataset.l1+' '+n+(cnt.dataset.alt?' · '+cnt.dataset.l2+' «'+cnt.dataset.alt+'»':'')):'';}
  }
  var tmr;q.addEventListener('input',function(){clearTimeout(tmr);tmr=setTimeout(function(){apply();var top=document.querySelector('.pr-body').getBoundingClientRect().top+scrollY-210;if(scrollY>top)scrollTo({top:top});},120);});
  q.addEventListener('keydown',function(e){if(e.key==='Escape'){q.value='';apply();}});
  chips.forEach(function(c){c.addEventListener('click',function(){cat=c.dataset.cat;chips.forEach(function(x){x.classList.toggle('on',x===c);});apply();
    var top=document.querySelector('.pr-body').getBoundingClientRect().top+scrollY-210;if(scrollY>top)scrollTo({top:top,behavior:'smooth'});});});
})();
/* медиа: YouTube по клику, Instagram «показать ещё» */
(function(){
  document.addEventListener('click',function(e){
    var b=e.target.closest('.yt-lite');
    if(b&&!b.querySelector('iframe')){var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.yt+'?autoplay=1&rel=0';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title=b.getAttribute('aria-label');b.appendChild(f);}
    var m=e.target.closest('[data-ig-more]');if(m){document.querySelector('.ig-grid').classList.add('all');}
  });
})();
