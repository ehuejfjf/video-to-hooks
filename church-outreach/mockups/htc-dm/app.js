(function(){
var b=document.querySelector('.menu-btn'),m=document.getElementById('menu');
if(b&&m)b.addEventListener('click',function(){var o=m.hidden;if(o){var h=document.querySelector('.hdr').getBoundingClientRect().bottom;m.style.paddingTop=(h+20)+'px';}m.hidden=!o;b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');document.body.style.overflow=o?'hidden':'';});
var d=document.querySelector('.dock'),f=document.querySelector('.ftr');
function dk(){if(!d||!f)return;d.classList.toggle('away',f.getBoundingClientRect().top<innerHeight);}
addEventListener('scroll',dk,{passive:true});dk();
var calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
[].forEach.call(document.querySelectorAll('video.clip'),function(v){if(calm){v.removeAttribute('autoplay');v.pause();return;}
 if('IntersectionObserver' in window)new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var p=v.play();if(p&&p.catch)p.catch(function(){});}else v.pause();});}).observe(v);});
})();