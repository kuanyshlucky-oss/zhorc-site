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
/* прейскурант: поиск и фильтр */
(function(){
  var q=document.querySelector('[data-pr-q]');if(!q)return;
  var secs=document.querySelectorAll('.pr-sec'),chips=document.querySelectorAll('.pr-chip'),none=document.querySelector('.pr-none'),cat='';
  function apply(){
    var v=q.value.trim().toLowerCase(),any=false;
    secs.forEach(function(s){
      var vis=0,okCat=!cat||s.dataset.cat===cat;
      s.querySelectorAll('.pr-row').forEach(function(r){var m=okCat&&(!v||r.dataset.q.indexOf(v)>-1);r.hidden=!m;if(m)vis++;});
      s.hidden=!vis;if(vis)any=true;
    });
    none.hidden=any;
  }
  q.addEventListener('input',function(){apply();var top=document.querySelector('.pr-body').getBoundingClientRect().top+scrollY-210;if(scrollY>top)scrollTo({top:top});});
  chips.forEach(function(c){c.addEventListener('click',function(){cat=c.dataset.cat;chips.forEach(function(x){x.classList.toggle('on',x===c);});apply();
    var top=document.querySelector('.pr-body').getBoundingClientRect().top+scrollY-210;if(scrollY>top)scrollTo({top:top,behavior:'smooth'});});});
})();
