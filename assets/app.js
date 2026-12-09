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
