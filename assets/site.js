(function(){"use strict";
  /* header shadow */
  var hdr=document.querySelector(".hdr");
  var os=function(){hdr.classList.toggle("scrolled",scrollY>8)};
  addEventListener("scroll",os,{passive:true});os();

  /* mobile menu */
  var tgl=document.getElementById("tgl"),nav=document.getElementById("nav"),mob=document.getElementById("mob");
  tgl.addEventListener("click",function(){var o=nav.classList.toggle("open");tgl.setAttribute("aria-expanded",o)});
  mob.querySelectorAll("a").forEach(function(a){a.addEventListener("click",function(){nav.classList.remove("open");tgl.setAttribute("aria-expanded","false")})});

  /* reveal + journal posting */
  var rm=matchMedia("(prefers-reduced-motion: reduce)").matches;
  if(!rm&&"IntersectionObserver" in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{threshold:.12,rootMargin:"0px 0px -40px 0px"});
    document.querySelectorAll(".rv").forEach(function(e){io.observe(e)});
    var j=document.getElementById("journal");
    if(j){var jo=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){j.classList.add("posted");jo.unobserve(j)}})},{threshold:.35});jo.observe(j);}
  }else{
    document.querySelectorAll(".rv").forEach(function(e){e.classList.add("in")});
    var jj=document.getElementById("journal"); if(jj)jj.classList.add("posted");
  }

  /* footer year */
  document.getElementById("yr").textContent=new Date().getFullYear();

  /* lead-capture form (Formspree AJAX) */
  var lf=document.getElementById("leadForm");
  if(lf){
    lf.addEventListener("submit",function(ev){
      ev.preventDefault();
      var status=document.getElementById("formStatus");
      var btn=document.getElementById("formSubmit");
      status.className="form-status";status.textContent="";
      if(!lf.checkValidity()){lf.reportValidity();return;}
      var orig=btn.innerHTML;btn.disabled=true;btn.innerHTML="Sending…";
      fetch(lf.getAttribute("action"),{method:"POST",body:new FormData(lf),headers:{"Accept":"application/json"}})
        .then(function(r){
          if(r.ok){
            document.getElementById("formWrap").style.display="none";
            document.getElementById("formSuccess").classList.add("show");
          }else{
            return r.json().then(function(d){
              var msg=(d&&d.errors&&d.errors.map(function(e){return e.message}).join(", "))||"Something went wrong.";
              throw new Error(msg);
            });
          }
        })
        .catch(function(err){
          status.className="form-status err show";
          status.textContent=(err&&err.message?err.message+" ":"")+"Couldn't send right now — please email prolionltd@gmail.com or message us on WhatsApp.";
          btn.disabled=false;btn.innerHTML=orig;
        });
    });
  }
})();
