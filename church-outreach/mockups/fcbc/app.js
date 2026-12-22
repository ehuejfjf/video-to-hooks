
(function(){
  var btn=document.querySelector('.menu-btn'),menu=document.getElementById('menu');
  function setMenu(open){
    btn.setAttribute('aria-expanded',open);btn.setAttribute('aria-label',open?'Close menu':'Open menu');
    menu.hidden=!open;document.body.style.overflow=open?'hidden':'';
    if(open){var h=document.querySelector('.hdr');menu.style.paddingTop=(h.getBoundingClientRect().bottom+28)+'px';var a=menu.querySelector('a');a&&a.focus();}
  }
  btn&&btn.addEventListener('click',function(){setMenu(btn.getAttribute('aria-expanded')!=='true')});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&menu&&!menu.hidden){setMenu(false);btn.focus();}});
  menu&&menu.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
  var dock=document.querySelector('.dock'),hero=document.querySelector('.hero,.phead');
  function dk(){if(!dock)return;var show=window.scrollY>(hero?hero.offsetHeight:300);dock.classList.toggle('show',show);dock.setAttribute('aria-hidden',!show);dock.querySelectorAll('a').forEach(function(a){a.tabIndex=show?0:-1});}
  window.addEventListener('scroll',dk,{passive:true});dk();
  var chips=document.querySelectorAll('.chip');
  chips.forEach(function(c){c.addEventListener('click',function(){
    var f=c.getAttribute('data-filter');
    chips.forEach(function(x){x.setAttribute('aria-pressed',x===c)});
    document.querySelectorAll('.sitem').forEach(function(it){it.hidden=!(f==='All'||it.getAttribute('data-lang')===f)});
  })});
})();
