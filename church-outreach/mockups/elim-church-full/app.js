
// Drawer and search overlays
document.querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',()=>{
  const el=document.getElementById(b.dataset.open); el.hidden=false; document.body.style.overflow='hidden';
  if(b.dataset.open==='search'){const q=document.getElementById('q'); q.value=''; render(''); setTimeout(()=>q.focus(),50);}
}));
document.querySelectorAll('.overlay').forEach(o=>o.addEventListener('click',e=>{
  if(e.target===o||e.target.closest('[data-close]')){o.hidden=true;document.body.style.overflow='';}
}));
document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('.overlay').forEach(o=>{o.hidden=true;document.body.style.overflow='';});});

// Simple site search
const PAGES=[
 ['Plan a visit','plan-a-visit.html','first time new parking kids directions mrt bus boon keng'],
 ['Service times','services.html','sunday 9am 11am english worship communion'],
 ['Mandarin, Teochew and Myanmar','congregations.html','chinese mandarin teochew myanmar 华语 潮州'],
 ['Sermons','watch.html','sermon video youtube message'],
 ['Care Cells','ministries.html#care-cells','cell group small group friday'],
 ['Ekids','ministries.html#ekids','children kids sunday school'],
 ['Radi8 Youth','ministries.html#radi8','youth teens tertiary young people'],
 ['Weekly gatherings','events.html','prayer meeting miracle moments wednesday e-cafe events'],
 ['Who we are','about.html','vision values leadership pastors team'],
 ['Our history','history.html','1928 history heritage building'],
 ['Give','give.html','give tithe offering paynow donate missions pledge'],
 ['Contact us','contact.html','contact phone whatsapp email'],
];
function render(q){
  const r=document.getElementById('results'); if(!r)return; q=q.trim().toLowerCase();
  const list=PAGES.filter(p=>!q||(p[0]+' '+p[2]).toLowerCase().includes(q));
  r.innerHTML=list.length?list.map(p=>`<a href="${p[1]}"><span>${p[0]}</span><small>${p[1].replace('.html','')}</small></a>`).join(''):'<p style="padding:14px;color:#5d6c64">No results. Try "visit", "youth" or "give".</p>';
}
const qi=document.getElementById('q'); if(qi) qi.addEventListener('input',e=>render(e.target.value));

// Hero carousel
const car=document.querySelector('[data-carousel]');
if(car){
  const slides=[...car.querySelectorAll('.slide')], dots=[...car.querySelectorAll('.dot')]; let i=0, t;
  const go=n=>{slides[i].classList.remove('on');dots[i].classList.remove('on');i=(n+slides.length)%slides.length;slides[i].classList.add('on');dots[i].classList.add('on');};
  const auto=()=>{clearInterval(t);t=setInterval(()=>go(i+1),6000);};
  car.querySelector('.next').addEventListener('click',()=>{go(i+1);auto();});
  car.querySelector('.prev').addEventListener('click',()=>{go(i-1);auto();});
  dots.forEach((d,n)=>d.addEventListener('click',()=>{go(n);auto();}));
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches) auto();
}

// Horizontal cards
document.querySelectorAll('[data-scroll]').forEach(b=>b.addEventListener('click',()=>{
  const h=document.getElementById('hscroll'); h.scrollBy({left:h.clientWidth*0.8*Number(b.dataset.scroll),behavior:'smooth'});
}));

// Forms (concept only: show a thank-you message)
document.querySelectorAll('[data-form]').forEach(f=>f.addEventListener('submit',e=>{
  e.preventDefault(); f.querySelector('.thanks').hidden=false; f.querySelector('button[type=submit]').disabled=true;
}));

// keep hidden carousel slides out of keyboard and screen reader focus
document.querySelectorAll('[data-carousel]').forEach(c=>{
  const sync=()=>c.querySelectorAll('.slide').forEach(s=>{ if(s.classList.contains('on')) s.removeAttribute('inert'); else s.setAttribute('inert',''); });
  new MutationObserver(sync).observe(c,{subtree:true,attributes:true,attributeFilter:['class']}); sync();
});
