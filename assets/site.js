(function(){"use strict";
  var d=document,root=d.documentElement;
  root.classList.remove("no-js");
  var RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $$=function(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))};

  /* header state + scroll progress */
  var hdr=d.querySelector(".hdr"),prog=d.querySelector(".prog"),ticking=false;
  function onScroll(){
    if(hdr)hdr.classList.toggle("scrolled",scrollY>8);
    if(prog){var h=root.scrollHeight-innerHeight;prog.style.transform="scaleX("+(h>0?scrollY/h:0)+")"}
    stepsProgress();ticking=false;
  }
  addEventListener("scroll",function(){if(!ticking){ticking=true;requestAnimationFrame(onScroll)}},{passive:true});

  /* mobile menu */
  var tgl=d.getElementById("tgl"),nav=d.getElementById("nav"),mob=d.getElementById("mob");
  if(tgl&&nav&&mob){
    tgl.addEventListener("click",function(){var o=nav.classList.toggle("open");tgl.setAttribute("aria-expanded",o);tgl.setAttribute("aria-label",o?"Close menu":"Open menu")});
    $$("a",mob).forEach(function(a){a.addEventListener("click",function(){nav.classList.remove("open");tgl.setAttribute("aria-expanded","false")})});
  }

  /* reveal on scroll */
  var targets=$$(".rv,.rv-s,.anim,.chart,.widgets,[data-count]");
  if(RM||!("IntersectionObserver" in window)){
    targets.forEach(function(e){e.classList.add("in","drawn");if(e.dataset.count)e.textContent=fmt(+e.dataset.count,e)});
  }else{
    var io=new IntersectionObserver(function(es){es.forEach(function(e){
      if(!e.isIntersecting)return;var t=e.target;
      t.classList.add("in");if(t.classList.contains("chart"))t.classList.add("drawn");
      if(t.dataset.count)countUp(t);
      io.unobserve(t);
    })},{threshold:.15,rootMargin:"0px 0px -40px 0px"});
    targets.forEach(function(e){io.observe(e)});
  }
  function fmt(v,el){return (el.dataset.pre||"")+Math.round(v).toLocaleString("en-NG")+(el.dataset.suf||"")}
  function countUp(el){
    var to=+el.dataset.count,t0=null,dur=1400;
    function f(t){if(!t0)t0=t;var p=Math.min((t-t0)/dur,1),e=1-Math.pow(1-p,3);el.textContent=fmt(to*e,el);if(p<1)requestAnimationFrame(f)}
    requestAnimationFrame(f);
  }

  /* rotating headline word */
  $$(".rot").forEach(function(r){
    var w=$$("span",r);if(w.length<2||RM)return;var i=0;
    setInterval(function(){var a=w[i];a.classList.remove("on");a.classList.add("out");
      i=(i+1)%w.length;var b=w[i];b.classList.remove("out");void b.offsetWidth;b.classList.add("on");
      setTimeout(function(){a.classList.remove("out")},700);
    },2600);
  });

  /* method steps light up as the section scrolls through */
  var steps=d.querySelector(".steps");
  function stepsProgress(){
    if(!steps)return;
    var r=steps.getBoundingClientRect(),p=(innerHeight*.75-r.top)/(r.height+innerHeight*.25);
    p=Math.max(0,Math.min(1,p));steps.style.setProperty("--p",p);
    $$(".step",steps).forEach(function(s,i,a){s.classList.toggle("lit",p>=i/(a.length-1)*0.98||RM)});
  }

  /* pointer tilt on cards */
  if(!RM&&matchMedia("(hover:hover)").matches){
    $$("[data-tilt]").forEach(function(c){
      c.addEventListener("pointermove",function(e){var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
        c.style.transform="perspective(1000px) rotateX("+(-y*5)+"deg) rotateY("+(x*6)+"deg) translateY(-4px)"});
      c.addEventListener("pointerleave",function(){c.style.transform=""});
    });
  }

  /* tabbed galleries */
  $$("[data-gal]").forEach(function(g){
    var tabs=$$(".gal-tab",g),slides=$$(".gal-stack > *",g),i=0,timer=null,dur=6000;
    g.style.setProperty("--dur",dur/1000+"s");
    function show(n,focus){
      i=(n+tabs.length)%tabs.length;
      tabs.forEach(function(t,k){var on=k===i;t.setAttribute("aria-selected",on);t.tabIndex=on?0:-1;
        if(on){t.style.animation="none";void t.offsetWidth;t.style.animation=""}});
      slides.forEach(function(s,k){s.classList.toggle("on",k===i);s.setAttribute("aria-hidden",k!==i)});
      if(focus)tabs[i].focus();
    }
    function play(){if(RM)return;clearInterval(timer);timer=setInterval(function(){show(i+1)},dur)}
    tabs.forEach(function(t,k){
      t.addEventListener("click",function(){show(k);play()});
      t.addEventListener("keydown",function(e){
        if(e.key==="ArrowDown"||e.key==="ArrowRight"){e.preventDefault();show(i+1,true);play()}
        if(e.key==="ArrowUp"||e.key==="ArrowLeft"){e.preventDefault();show(i-1,true);play()}
      });
    });
    g.addEventListener("pointerenter",function(){clearInterval(timer);g.classList.add("paused")});
    g.addEventListener("pointerleave",function(){g.classList.remove("paused");play()});
    show(0);play();
  });

  /* phone screens crossfade */
  $$("[data-cycle]").forEach(function(s){
    var im=$$("img",s),i=0;if(im.length<2||RM)return;
    setInterval(function(){im[i].classList.remove("on");i=(i+1)%im.length;im[i].classList.add("on")},+s.dataset.cycle||3200);
  });

  /* quick-add typing demo */
  var qa=d.querySelector("[data-qa]");
  if(qa){
    var typed=qa.querySelector(".typed"),out=d.querySelector(qa.dataset.qa);
    var demos=JSON.parse(qa.dataset.demos);
    var di=0;
    function render(o){out.innerHTML=o.map(function(p){return '<span>'+p[0]+' <b>'+p[1]+'</b></span>'}).join("")}
    function run(){
      var dm=demos[di],txt=dm.t,k=0;render(dm.o);var chips=$$("span",out);
      if(RM){typed.textContent=txt;chips.forEach(function(c){c.classList.add("on")});return}
      typed.textContent="";
      (function type(){
        if(k<=txt.length){typed.textContent=txt.slice(0,k++);setTimeout(type,70+Math.random()*60)}
        else{chips.forEach(function(c,n){setTimeout(function(){c.classList.add("on")},250+n*220)});
          setTimeout(function(){di=(di+1)%demos.length;run()},3600)}
      })();
    }
    var qo=new IntersectionObserver(function(es){if(es[0].isIntersecting){run();qo.disconnect()}},{threshold:.4});
    qo.observe(qa);
  }

  /* footer year */
  var yr=d.getElementById("yr");if(yr)yr.textContent=new Date().getFullYear();

  /* lead-capture form (Formspree) */
  var lf=d.getElementById("leadForm");
  if(lf){
    lf.addEventListener("submit",function(ev){
      ev.preventDefault();
      var status=d.getElementById("formStatus"),btn=d.getElementById("formSubmit");
      status.className="form-status";status.textContent="";
      if(!lf.checkValidity()){lf.reportValidity();return}
      var orig=btn.innerHTML;btn.disabled=true;btn.textContent="Sending…";
      fetch(lf.getAttribute("action"),{method:"POST",body:new FormData(lf),headers:{"Accept":"application/json"}})
        .then(function(r){
          if(r.ok){d.getElementById("formWrap").style.display="none";d.getElementById("formSuccess").classList.add("show");return}
          return r.json().then(function(dd){throw new Error((dd&&dd.errors&&dd.errors.map(function(e){return e.message}).join(", "))||"Something went wrong.")});
        })
        .catch(function(err){
          status.className="form-status err show";
          status.textContent=(err&&err.message?err.message+" ":"")+"Couldn't send right now — please email prolionltd@gmail.com or message us on WhatsApp.";
          btn.disabled=false;btn.innerHTML=orig;
        });
    });
  }

  onScroll();
})();
