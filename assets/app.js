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
