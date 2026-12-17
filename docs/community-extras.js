"use strict";(()=>{const dialog=document.getElementById("memorial-tribute"),open=document.getElementById("memorial-tribute-open");if(dialog&&open){open.addEventListener("click",()=>{if(!dialog.open)dialog.showModal()});for(const id of ["memorial-tribute-close","memorial-tribute-continue"])document.getElementById(id)?.addEventListener("click",()=>dialog.close());dialog.addEventListener("click",e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close()}});dialog.addEventListener("close",()=>open.focus())}const ribbon=document.querySelector(".github-star-ribbon");if(!ribbon)return;const count=ribbon.querySelector("[data-github-stars]");fetch("https://api.github.com/repos/"+ribbon.dataset.repo,{credentials:"omit",referrerPolicy:"no-referrer"}).then(r=>{if(!r.ok)throw Error("unavailable");return r.json()}).then(d=>{if(!Number.isSafeInteger(d.stargazers_count)||d.stargazers_count<0)return;count.textContent=d.stargazers_count.toLocaleString("en-US");count.hidden=false;ribbon.title="Star this project on GitHub · "+count.textContent+" stars";ribbon.setAttribute("aria-label",ribbon.title)}).catch(()=>{})})();
/* Shared, locally saved motion setting; system reduced-motion is the default. */
(function(){
  "use strict";
  var control=document.getElementById("motion-setting");if(!control)return;
  var root=document.documentElement,key="mb-hub-motion",media=window.matchMedia("(prefers-reduced-motion: reduce)"),choice="system";
  try{var s=localStorage.getItem(key);if(s==="on"||s==="off")choice=s}catch(e){}
  function paint(){root.dataset.motion=choice==="system"?(media.matches?"off":"on"):choice;control.value=choice;control.title="Motion: "+choice}
  control.addEventListener("change",function(){choice=control.value;try{if(choice==="system")localStorage.removeItem(key);else localStorage.setItem(key,choice)}catch(e){}paint()});
  function systemChanged(){if(choice==="system")paint()}
  if(media.addEventListener)media.addEventListener("change",systemChanged);else if(media.addListener)media.addListener(systemChanged);
  paint();
})();
