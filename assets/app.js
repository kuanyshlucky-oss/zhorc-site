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
/* Версия для слабовидящих: панель (шрифт, цвет, картинки) и озвучка текста */
(function(){
  var root=document.documentElement,kk=root.lang==='kk',hdr=document.querySelector('.header');if(!hdr)return;
  var L=kk?{size:'Қаріп',color:'Түс',img:'Суреттер',voice:'Дыбыстау',read:'▶ Беттi оқу',pause:'⏸ Кідіру',stop:'■ Тоқтату',hover:'Нұсқағанда оқу',rate:'Жылдамдық',off:'Кәдімгі нұсқа',on:'Қосулы',offi:'Өшірулі',nov:'Бұл браузерде дыбыстау жоқ'}
               :{size:'Шрифт',color:'Цвет',img:'Картинки',voice:'Озвучка',read:'▶ Читать страницу',pause:'⏸ Пауза',stop:'■ Стоп',hover:'Читать при наведении',rate:'Скорость',off:'Обычная версия',on:'Вкл',offi:'Выкл',nov:'Озвучка не поддерживается браузером'};
  function get(k,d){try{var v=localStorage.getItem('a11y-'+k);return v===null?d:v;}catch(e){return d;}}
  function set(k,v){try{localStorage.setItem('a11y-'+k,v);}catch(e){}}
  var bar=document.createElement('div');bar.className='a11y-bar';bar.setAttribute('role','region');bar.setAttribute('aria-label',kk?'Нашар көретіндерге арналған баптаулар':'Настройки для слабовидящих');
  bar.innerHTML='<div class="wrap">'+
    '<div class="grp"><span class="lbl">'+L.size+'</span><button type="button" data-fs="0" style="font-size:14px">A</button><button type="button" data-fs="1" style="font-size:18px">A</button><button type="button" data-fs="2" style="font-size:22px">A</button></div>'+
    '<div class="grp"><span class="lbl">'+L.color+'</span><button type="button" class="c-wb" data-c="wb" aria-label="Ч/Б">Ц</button><button type="button" class="c-bw" data-c="bw" aria-label="Б/Ч">Ц</button><button type="button" class="c-by" data-c="by" aria-label="Синий">Ц</button></div>'+
    '<div class="grp"><span class="lbl">'+L.img+'</span><button type="button" data-img>'+L.on+'</button></div>'+
    '<div class="grp"><span class="lbl">'+L.voice+'</span><button type="button" data-tts="read">'+L.read+'</button><button type="button" data-tts="pause">'+L.pause+'</button><button type="button" data-tts="stop">'+L.stop+'</button><button type="button" data-tts="hover">'+L.hover+'</button>'+
    '<button type="button" data-rate aria-label="'+L.rate+'">1×</button></div>'+
    '<button type="button" class="off" data-a11y>'+L.off+'</button></div>';
  hdr.insertAdjacentElement('afterend',bar);
  function applyAll(){
    var fs=get('fs','1');root.classList.remove('fs1','fs2');if(fs!=='0')root.classList.add('fs'+fs);
    bar.querySelectorAll('[data-fs]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.fs===fs?'true':'false');});
    var c=get('c','wb');root.classList.remove('c-bw','c-by');if(c!=='wb')root.classList.add('c-'+c);
    bar.querySelectorAll('[data-c]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.c===c?'true':'false');});
    var img=get('img','1')==='1';root.classList.toggle('noimg',!img);var ib=bar.querySelector('[data-img]');ib.textContent=img?L.on:L.offi;ib.setAttribute('aria-pressed',img?'true':'false');
    var hv=get('hover','0')==='1';root.classList.toggle('tts-hover',hv);bar.querySelector('[data-tts="hover"]').setAttribute('aria-pressed',hv?'true':'false');
    bar.querySelector('[data-rate]').textContent=get('rate','1')+'×';
  }
  applyAll();
  /* озвучка */
  var S=window.speechSynthesis,queue=[],idx=0,cur=null,voice=null;
  function pickVoice(){if(!S)return;var vs=S.getVoices();voice=null;
    var want=kk?['kk','ru']:['ru'];for(var w=0;w<want.length&&!voice;w++)for(var i=0;i<vs.length;i++)if(vs[i].lang.toLowerCase().indexOf(want[w])===0){voice=vs[i];break;}}
  if(S){pickVoice();S.onvoiceschanged=pickVoice;}
  function mark(el){if(cur)cur.classList.remove('speaking');cur=el;if(el){el.classList.add('speaking');var r=el.getBoundingClientRect();if(r.top<120||r.bottom>innerHeight)el.scrollIntoView({block:'center',behavior:'smooth'});}}
  function say(text,el,onend){if(!S){alertNo();return;}var u=new SpeechSynthesisUtterance(text);if(voice){u.voice=voice;u.lang=voice.lang;}else u.lang=kk?'kk-KZ':'ru-RU';
    u.rate=+get('rate','1');u.onstart=function(){mark(el);};u.onend=function(){if(onend)onend();};u.onerror=function(){if(onend)onend();};S.speak(u);}
  function alertNo(){var b=bar.querySelector('[data-tts="read"]');b.textContent=L.nov;b.disabled=true;}
  function txt(el){return (el.getAttribute('aria-label')&&!el.textContent.trim()?el.getAttribute('aria-label'):el.innerText||'').replace(/\s+/g,' ').trim();}
  function collect(){var main=document.getElementById('main')||document.body,out=[];
    main.querySelectorAll('h1,h2,h3,p,li,th,td,figcaption,.pr-name,.stat,blockquote,summary').forEach(function(el){
      if(el.closest('[hidden],template,.a11y-bar,nav.crumbs'))return;if(el.offsetParent===null)return;
      if(el.parentElement&&el.parentElement.closest('li,p,td,.stat')&&!/^(H\d|P)$/.test(el.tagName))return;
      var t=txt(el);if(t.length>1)out.push(el);});
    return out;}
  function next(){if(idx>=queue.length){mark(null);return;}var el=queue[idx++];var t=txt(el);
    var row=el.closest('.pr-row');if(row&&el.classList.contains('pr-name')){var p=row.querySelector('.pr-price');if(p)t+=', '+txt(p).replace('₸',kk?'теңге':'тенге');}
    say(t,el,next);}
  function stop(){if(S)S.cancel();queue=[];idx=0;mark(null);}
  var ht;
  document.addEventListener('mouseover',function(e){if(!root.classList.contains('tts-hover')||!S)return;
    var el=e.target.closest('main p,main li,main h1,main h2,main h3,main td,main th,main figcaption,main .pr-row,main a,main button,.footer a');if(!el||el===cur)return;
    clearTimeout(ht);ht=setTimeout(function(){stop();var t=txt(el);if(t)say(t,el,function(){mark(null);});},350);});
  document.addEventListener('focusin',function(e){if(!root.classList.contains('tts-hover')||!S)return;var el=e.target;if(el.closest('.a11y-bar'))return;var t=txt(el);if(t){stop();say(t,el,function(){mark(null);});}});
  bar.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
    if(b.dataset.fs){set('fs',b.dataset.fs);applyAll();}
    else if(b.dataset.c){set('c',b.dataset.c);applyAll();}
    else if(b.hasAttribute('data-img')){set('img',get('img','1')==='1'?'0':'1');applyAll();}
    else if(b.hasAttribute('data-rate')){var r={'1':'1.25','1.25':'1.5','1.5':'0.75','0.75':'1'}[get('rate','1')]||'1';set('rate',r);applyAll();}
    else if(b.dataset.tts==='read'){if(!S)return alertNo();if(S.paused){S.resume();return;}stop();queue=collect();next();}
    else if(b.dataset.tts==='pause'){if(S){if(S.paused)S.resume();else S.pause();}}
    else if(b.dataset.tts==='stop'){stop();}
    else if(b.dataset.tts==='hover'){set('hover',get('hover','0')==='1'?'0':'1');applyAll();if(get('hover','0')==='0')stop();}
    else if(b.hasAttribute('data-a11y')){stop();}
  });
  document.addEventListener('keydown',function(e){if(e.key==='Escape')stop();});
  window.addEventListener('pagehide',stop);
})();
/* Поиск по сайту */
(function(){
  var dlg=document.querySelector('.sdlg');if(!dlg)return;
  var inp=dlg.querySelector('[data-sq]'),ul=dlg.querySelector('.sres'),here=dlg.dataset.here||'',data=null,loading=null;
  var KZ={'ә':'а','і':'и','ң':'н','ғ':'г','ү':'у','ұ':'у','қ':'к','ө':'о','һ':'х','ё':'е','й':'и'};
  function norm(s){return s.toLowerCase().replace(/[әіңғүұқөһёй]/g,function(c){return KZ[c];});}
  function stem(t){return t.length>5?t.slice(0,t.length-(t.length>7?2:1)):t;}
  function load(){if(data||loading)return loading;loading=fetch(dlg.dataset.idx).then(function(r){return r.json();}).then(function(j){data=j.map(function(d){d.n=norm(d.t+' '+d.x);d.nt=norm(d.t);return d;});}).catch(function(){data=[];});return loading;}
  function esc(s){return s.replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  function snip(d,toks){var nx=norm(d.x),i=-1;for(var k=0;k<toks.length&&i<0;k++)i=nx.indexOf(toks[k]);if(i<0)return d.x.slice(0,140)+'…';var a=Math.max(0,i-60);return (a?'…':'')+d.x.slice(a,a+170)+'…';}
  function hl(s,toks){var out=esc(s);toks.forEach(function(t){if(t.length<2)return;var n=norm(out),i=n.indexOf(t);if(i>-1)out=out.slice(0,i)+'<mark class="pr-hl">'+out.slice(i,i+t.length)+'</mark>'+out.slice(i+t.length);});return out;}
  function run(){var v=inp.value.trim();if(!v){ul.innerHTML='';return;}var toks=norm(v).split(/\s+/).filter(Boolean).map(stem);
    load().then(function(){var res=data.map(function(d){var sc=0;for(var i=0;i<toks.length;i++){var t=toks[i];if(d.n.indexOf(t)<0)return null;sc+=(d.nt.indexOf(t)>-1?10:1);}if(d.u.indexOf('news/')===0)sc-=0.5;return {d:d,s:sc};}).filter(Boolean).sort(function(a,b){return b.s-a.s;}).slice(0,12);
      ul.innerHTML=res.length?res.map(function(r){var d=r.d;return '<li><a href="'+here+d.u+'"><b>'+hl(d.t,toks)+'</b><small>'+hl(snip(d,toks),toks)+'</small></a></li>';}).join(''):'<li class="empty">'+ul.dataset.empty+'</li>';});}
  var tm;inp.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(run,120);});
  inp.addEventListener('keydown',function(e){if(e.key==='Enter'){var a=ul.querySelector('a');if(a)location.href=a.href;}if(e.key==='ArrowDown'){var a2=ul.querySelector('a');if(a2){e.preventDefault();a2.focus();}}});
  ul.addEventListener('keydown',function(e){var a=e.target.closest('li');if(!a)return;if(e.key==='ArrowDown'&&a.nextElementSibling){e.preventDefault();a.nextElementSibling.querySelector('a').focus();}if(e.key==='ArrowUp'){e.preventDefault();(a.previousElementSibling?a.previousElementSibling.querySelector('a'):inp).focus();}});
  function open(){load();dlg.showModal?dlg.showModal():dlg.setAttribute('open','');setTimeout(function(){inp.focus();},30);}
  document.addEventListener('click',function(e){if(e.target.closest('[data-search]'))open();if(e.target.closest('[data-sclose]')||e.target===dlg)dlg.close();});
  document.addEventListener('keydown',function(e){if((e.key==='/'&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName))||((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k')){e.preventDefault();open();}});
})();
/* Поиск по новостям */
(function(){
  var q=document.querySelector('[data-nq]');if(!q)return;var cards=document.querySelectorAll('.news-card'),none=document.querySelector('[data-nnone]');
  var KZ={'ә':'а','і':'и','ң':'н','ғ':'г','ү':'у','ұ':'у','қ':'к','ө':'о','һ':'х','ё':'е','й':'и'};
  function norm(s){return s.toLowerCase().replace(/[әіңғүұқөһёй]/g,function(c){return KZ[c];});}
  cards.forEach(function(c){c._n=norm(c.textContent);});
  q.addEventListener('input',function(){var t=norm(q.value.trim()).split(/\s+/).filter(Boolean).map(function(x){return x.length>5?x.slice(0,x.length-(x.length>7?2:1)):x;}),n=0;cards.forEach(function(c){var m=t.every(function(x){return c._n.indexOf(x)>-1;});c.style.display=m?'':'none';if(m)n++;});none.hidden=n>0;});
})();
/* Форма обращения → письмо */
(function(){
  var f=document.querySelector('.cform');if(!f)return;
  f.addEventListener('submit',function(e){e.preventDefault();var ok=true;
    ['name','msg'].forEach(function(n){var el=f.elements[n];var bad=!el.value.trim();el.classList.toggle('bad',bad);if(bad&&ok){el.focus();ok=false;}});
    if(!ok)return;
    var subj=f.elements.topic.value+' — '+f.elements.name.value.trim();
    var body=f.elements.msg.value.trim()+'\n\n'+f.elements.name.value.trim()+(f.elements.phone.value.trim()?'\n'+f.elements.phone.value.trim():'');
    location.href='mailto:'+f.dataset.mail+'?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(body);
  });
})();
