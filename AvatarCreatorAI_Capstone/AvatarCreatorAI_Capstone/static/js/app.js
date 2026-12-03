(() => {
  "use strict";
  const $ = (s, root=document) => root.querySelector(s);
  const $$ = (s, root=document) => [...root.querySelectorAll(s)];
  const palettes = {
    studio:{name:"Studio Portrait",bg:"#c8c0ff",shirt:"#6e63bb",hair:"#493044",accent:"#a99aff"},
    pixel:{name:"Pixel Pop",bg:"#ffd1b5",shirt:"#db765c",hair:"#312b48",accent:"#f2a079"},
    soft:{name:"Soft Pastel",bg:"#f6cce2",shirt:"#a96e9a",hair:"#75475e",accent:"#e8a3cf"},
    midnight:{name:"Midnight Pro",bg:"#202944",shirt:"#6476ac",hair:"#171a2a",accent:"#89a2ff"},
    sunrise:{name:"Sunrise",bg:"#ffd4ad",shirt:"#cf795d",hair:"#60372d",accent:"#ffb47c"},
    mint:{name:"Mint Mode",bg:"#b8f0df",shirt:"#4c9d8b",hair:"#2b453f",accent:"#65d7bc"}
  };
  const defaults = {preset:"studio",name:"My Creative Self",skin:"#f2c7a5",hairStyle:"wavy",expression:"smile",accessory:"none",bg:"#c8c0ff"};
  let state = {...defaults};
  let saved = [];
  try { saved = JSON.parse(localStorage.getItem("avatarcreator.saved") || "[]"); if(!Array.isArray(saved)) saved=[]; } catch { saved=[]; }
  const escapeXml = s => String(s).replace(/[<>&'"]/g, c => ({"<":"&lt;",">":"&gt;","&":"&amp;","'":"&apos;",'"':"&quot;"}[c]));
  function hairShape(style, color) {
    const c=color;
    if(style==="short") return `<path d="M61 88 Q50 35 83 28 Q118 8 145 35 Q171 45 160 88 L149 67 Q125 53 105 58 Q82 58 68 77Z" fill="${c}"/>`;
    if(style==="curly") return `<g fill="${c}"><circle cx="68" cy="47" r="20"/><circle cx="89" cy="32" r="20"/><circle cx="112" cy="28" r="20"/><circle cx="137" cy="38" r="21"/><circle cx="153" cy="58" r="18"/><path d="M60 54 Q54 87 69 113 L80 101 L78 66Z"/><path d="M151 55 Q171 82 154 116 L143 101 L143 65Z"/></g>`;
    if(style==="long") return `<path d="M61 82 Q45 29 84 22 Q125 3 151 32 Q174 50 159 91 L164 150 Q145 164 136 145 L140 70 Q112 53 83 69 L83 144 Q69 162 54 146 L60 91Z" fill="${c}"/>`;
    if(style==="bald") return `<path d="M66 70 Q60 30 100 27 Q140 23 155 62 L146 79 Q130 55 108 57 Q83 56 69 78Z" fill="${c}"/>`;
    return `<path d="M61 82 Q48 34 83 25 Q117 9 145 31 Q169 43 159 83 L149 66 Q135 50 118 55 Q90 48 71 75Z" fill="${c}"/>`;
  }
  function avatarSvg(opts=state) {
    const p=palettes[opts.preset]||palettes.studio, skin=opts.skin||defaults.skin, hair=p.hair, shirt=p.shirt;
    const bg=opts.bg||p.bg;
    const mouth = opts.expression==="cool" ? `<path d="M91 111 Q105 115 119 110" stroke="#673e42" stroke-width="3" stroke-linecap="round" fill="none"/>` :
      opts.expression==="happy" ? `<path d="M89 107 Q105 129 122 107 Q105 116 89 107Z" fill="#9d4d57"/><path d="M94 109 Q105 115 117 109" fill="none" stroke="#fff0e6" stroke-width="3"/>` :
      opts.expression==="calm" ? `<path d="M94 112 Q105 116 116 112" stroke="#75484b" stroke-width="2.5" stroke-linecap="round" fill="none"/>` :
      `<path d="M91 108 Q105 124 120 108" stroke="#8c4c4e" stroke-width="3" stroke-linecap="round" fill="none"/>`;
    let accessory="";
    if(opts.accessory==="glasses") accessory=`<g fill="none" stroke="#29263c" stroke-width="3"><circle cx="88" cy="91" r="12"/><circle cx="123" cy="91" r="12"/><path d="M100 90 Q105 87 111 90 M76 89 L70 86 M135 89 L141 86"/></g>`;
    if(opts.accessory==="sunglasses") accessory=`<g fill="#22263d" stroke="#17182b" stroke-width="2"><path d="M75 82 Q88 77 100 84 L98 97 Q87 104 79 95Z"/><path d="M111 84 Q124 77 137 82 L133 95 Q125 104 114 97Z"/><path d="M98 85 Q105 81 112 85"/></g>`;
    if(opts.accessory==="earrings") accessory=`<g fill="none" stroke="#f7d98c" stroke-width="3"><circle cx="67" cy="104" r="4"/><circle cx="145" cy="104" r="4"/></g>`;
    if(opts.accessory==="headphones") accessory=`<g fill="none" stroke="#27253e" stroke-width="8"><path d="M61 92 Q52 31 106 27 Q160 30 152 92" stroke-linecap="round"/><rect x="55" y="81" width="15" height="30" rx="7" fill="#7771bc" stroke="#28243f" stroke-width="3"/><rect x="143" y="81" width="15" height="30" rx="7" fill="#7771bc" stroke="#28243f" stroke-width="3"/></g>`;
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 245" role="img" aria-label="Custom illustrated avatar">
      <defs><linearGradient id="shirtGrad" x1="0" y1="0" x2="1" y2="1"><stop stop-color="${shirt}"/><stop offset="1" stop-color="${p.accent}"/></linearGradient><linearGradient id="skinGrad" x1="0" y1="0" x2="1" y2="1"><stop stop-color="${skin}"/><stop offset="1" stop-color="${skin}" stop-opacity=".82"/></linearGradient></defs>
      <ellipse cx="105" cy="229" rx="63" ry="8" fill="#111329" opacity=".18"/>
      <path d="M49 228 Q48 184 67 169 L85 159 L125 159 L144 169 Q163 184 162 228Z" fill="url(#shirtGrad)"/>
      <path d="M86 157 L85 179 Q105 200 125 179 L124 157Z" fill="${skin}"/>
      <path d="M78 174 L105 194 L132 174 L143 184 L128 212 L105 200 L82 212 L67 184Z" fill="#ffffff" opacity=".13"/>
      <ellipse cx="65" cy="94" rx="10" ry="15" fill="${skin}"/><ellipse cx="145" cy="94" rx="10" ry="15" fill="${skin}"/>
      <path d="M66 66 Q68 35 105 36 Q144 35 144 67 L143 104 Q139 139 105 151 Q71 139 67 104Z" fill="url(#skinGrad)"/>
      ${hairShape(opts.hairStyle||"wavy",hair)}
      <path d="M80 86 Q88 81 96 85" stroke="${hair}" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M114 85 Q122 81 130 86" stroke="${hair}" stroke-width="3" fill="none" stroke-linecap="round"/>
      <ellipse cx="88" cy="94" rx="3.2" ry="4" fill="#30283b"/><ellipse cx="122" cy="94" rx="3.2" ry="4" fill="#30283b"/>
      <circle cx="89" cy="93" r="1" fill="#fff"/><circle cx="123" cy="93" r="1" fill="#fff"/>
      <ellipse cx="79" cy="105" rx="7" ry="3" fill="#ee9c9c" opacity=".28"/><ellipse cx="132" cy="105" rx="7" ry="3" fill="#ee9c9c" opacity=".28"/>
      <path d="M105 94 L101 105 Q105 109 110 105" stroke="#bd866d" stroke-width="2" fill="none" stroke-linecap="round"/>
      ${mouth}
      ${accessory}
      <path d="M67 72 Q73 46 101 45 Q130 43 144 68" stroke="#ffffff" stroke-opacity=".13" stroke-width="3" fill="none"/>
      <circle cx="162" cy="53" r="3" fill="${p.accent}" opacity=".8"/><circle cx="51" cy="138" r="2" fill="${p.accent}" opacity=".8"/>
    </svg>`;
  }
  function renderAvatar() {
    const svg=avatarSvg();
    $("#avatarCanvas").innerHTML=svg;
    $("#avatarCanvas").style.background="transparent";
    $("#avatarStage").style.background=`radial-gradient(ellipse at 50% 48%, ${lighten(state.bg, .08)} 0%, ${state.bg} 100%)`;
    $("#previewName").textContent=state.name.trim()||"Untitled avatar";
    $("#previewStyle").textContent=palettes[state.preset].name;
    $("#styleLabel").textContent=palettes[state.preset].name;
    $$(".preset-card").forEach(b=>b.classList.toggle("selected",b.dataset.preset===state.preset));
    $$(".swatch").forEach(b=>b.classList.toggle("active",b.dataset.color===state.bg));
  }
  function lighten(hex, amount) {
    const n=parseInt(hex.replace("#",""),16), r=n>>16,g=(n>>8)&255,b=n&255;
    const mix=x=>Math.round(x+(255-x)*amount);
    return `rgb(${mix(r)},${mix(g)},${mix(b)})`;
  }
  function syncInputs() {
    $("#avatarName").value=state.name; $("#skinTone").value=state.skin; $("#hairStyle").value=state.hairStyle;
    $("#expression").value=state.expression; $("#accessory").value=state.accessory; $("#customColor").value=state.bg;
  }
  function setPreset(id) {
    if(!palettes[id]) return;
    state.preset=id; state.bg=palettes[id].bg;
    renderAvatar(); syncInputs();
  }
  function randomize() {
    const pick=a=>a[Math.floor(Math.random()*a.length)];
    state.preset=pick(Object.keys(palettes)); state.skin=pick(["#f2c7a5","#dba17b","#b87551","#8c5138","#f5d9c5","#6b3f2b"]);
    state.hairStyle=pick(["wavy","short","curly","long","bald"]); state.expression=pick(["smile","cool","happy","calm"]);
    state.accessory=pick(["none","glasses","sunglasses","earrings","headphones"]); state.bg=palettes[state.preset].bg;
    state.name="My "+pick(["Creative Self","Digital Self","Studio Avatar","New Look","Alter Ego"]);
    syncInputs(); renderAvatar(); toast("A fresh look, just for you!","success");
  }
  function toast(msg,type="success") {
    const el=document.createElement("div"); el.className=`toast ${type}`; el.textContent=msg;
    $("#toastRegion").appendChild(el); setTimeout(()=>el.remove(),3200);
  }
  function persist() { try { localStorage.setItem("avatarcreator.saved",JSON.stringify(saved)); } catch { toast("Browser storage is full. Export your avatar to keep it.","error"); } updateSavedCount(); }
  function updateSavedCount() { $("#savedCount").textContent=saved.length; }
  function showView(view) {
    const map={studio:"studioView",gallery:"galleryView",presets:"presetsView",brandkit:"brandkitView",settings:"settingsView"};
    Object.entries(map).forEach(([key,id])=>$("#"+id).classList.toggle("hidden",key!==view));
    $$(".nav-item").forEach(b=>b.classList.toggle("active",b.dataset.view===view));
    $("#breadcrumbCurrent").textContent=({studio:"Avatar Studio",gallery:"My creations",presets:"Style presets",brandkit:"Brand kit",settings:"Settings"})[view]||"Avatar Studio";
    if(view==="gallery") renderGallery(); if(view==="presets") renderPresetLibrary();
    $("#sidebar").classList.remove("open"); window.scrollTo({top:0,behavior:"smooth"});
  }
  function saveCurrent() {
    const id=Date.now().toString(36)+Math.random().toString(36).slice(2,7);
    const item={id,name:state.name.trim()||"Untitled avatar",preset:state.preset,skin:state.skin,hairStyle:state.hairStyle,expression:state.expression,accessory:state.accessory,bg:state.bg,createdAt:new Date().toISOString()};
    saved.unshift(item); saved=saved.slice(0,60); persist(); renderGallery(); toast("Avatar saved to My creations.","success");
  }
  function openSaveModal() { $("#saveName").value=state.name.trim()||"My avatar"; $("#saveModal").classList.remove("hidden"); setTimeout(()=>$("#saveName").focus(),50); }
  function closeSaveModal() { $("#saveModal").classList.add("hidden"); }
  function loadItem(item) { state={...defaults,...item}; syncInputs();renderAvatar();showView("studio");toast("Avatar loaded into the studio.","success"); }
  function renderGallery() {
    const grid=$("#galleryGrid"); grid.innerHTML="";
    $("#gallerySummary").textContent=`${saved.length} saved avatar${saved.length===1?"":"s"}`;
    $("#emptyGallery").classList.toggle("hidden",saved.length>0);
    saved.forEach(item=>{
      const card=document.createElement("article");card.className="gallery-card";
      const art=document.createElement("div");art.className="gallery-art";art.style.background=`radial-gradient(circle at 50% 40%, ${lighten(item.bg,.1)}, ${item.bg})`;art.innerHTML=avatarSvg(item);
      const meta=document.createElement("div");meta.className="gallery-card-meta";
      const info=document.createElement("div"),title=document.createElement("b"),sub=document.createElement("small");
      title.textContent=item.name;sub.textContent=`${(palettes[item.preset]||palettes.studio).name} · ${new Date(item.createdAt).toLocaleDateString()}`;info.append(title,sub);meta.append(info);
      const actions=document.createElement("div");actions.className="gallery-card-actions";
      const edit=document.createElement("button");edit.className="button button-ghost button-small";edit.textContent="Edit";edit.addEventListener("click",()=>loadItem(item));
      const dl=document.createElement("button");dl.className="button button-ghost button-small";dl.textContent="Export PNG";dl.addEventListener("click",()=>exportPng(item));
      const del=document.createElement("button");del.className="button button-ghost button-small";del.textContent="Delete";del.addEventListener("click",()=>{saved=saved.filter(x=>x.id!==item.id);persist();renderGallery();toast("Creation deleted.");});
      actions.append(edit,dl,del);card.append(art,meta,actions);grid.append(card);
    });
  }
  function renderPresetLibrary() {
    const root=$("#presetLibrary");root.innerHTML="";
    Object.entries(palettes).forEach(([id,p])=>{
      const card=document.createElement("article");card.className="library-card";
      const art=document.createElement("div");art.className="library-art";art.style.background=`radial-gradient(circle at 50% 40%, ${lighten(p.bg,.1)}, ${p.bg})`;
      const item={...defaults,preset:id,bg:p.bg};art.innerHTML=avatarSvg(item);
      const title=document.createElement("h3");title.textContent=p.name;
      const desc=document.createElement("p");desc.textContent=({studio:"A polished, versatile look for professional profiles.",pixel:"Bold color and playful energy for creative profiles.",soft:"A gentle pastel style with a warm, friendly feel.",midnight:"High contrast and modern tones for a confident identity.",sunrise:"Warm, optimistic color with a sunny personality.",mint:"Fresh green tones for a calm, modern aesthetic."})[id];
      const btn=document.createElement("button");btn.className="button button-ghost";btn.textContent="Customize this style →";btn.addEventListener("click",()=>{setPreset(id);showView("studio");});
      card.append(art,title,desc,btn);root.append(card);
    });
  }
  function svgBlob(opts=state) { return new Blob([avatarSvg(opts).replace("<svg ","<svg width=\"1024\" height=\"1195\" ")],{type:"image/svg+xml;charset=utf-8"}); }
  function exportSvg(opts=state) {
    const url=URL.createObjectURL(svgBlob(opts)),a=document.createElement("a");a.href=url;a.download=`${slug(opts.name||"avatar")}.svg`;document.body.append(a);a.click();a.remove();URL.revokeObjectURL(url);toast("SVG exported successfully.","success");
  }
  function slug(s){return String(s).toLowerCase().trim().replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"")||"avatar";}
  function exportPng(opts=state) {
    const svg=avatarSvg(opts).replace("<svg ","<svg width=\"1024\" height=\"1195\" ");
    const blob=new Blob([svg],{type:"image/svg+xml;charset=utf-8"}),url=URL.createObjectURL(blob),img=new Image();
    img.onload=()=>{
      const canvas=document.createElement("canvas");canvas.width=1024;canvas.height=1195;
      const ctx=canvas.getContext("2d");ctx.fillStyle=opts.bg||"#c8c0ff";ctx.fillRect(0,0,canvas.width,canvas.height);
      // Keep a soft circular background behind the avatar.
      ctx.save();ctx.globalAlpha=.18;ctx.fillStyle="#ffffff";ctx.beginPath();ctx.arc(512,490,370,0,Math.PI*2);ctx.fill();ctx.restore();
      ctx.drawImage(img,0,0,1024,1195);URL.revokeObjectURL(url);
      canvas.toBlob(out=>{if(!out){toast("Could not export PNG. Try SVG instead.","error");return;}const u=URL.createObjectURL(out),a=document.createElement("a");a.href=u;a.download=`${slug(opts.name||"avatar")}.png`;document.body.append(a);a.click();a.remove();URL.revokeObjectURL(u);toast("1024px PNG exported successfully.","success");},"image/png");
    };
    img.onerror=()=>{URL.revokeObjectURL(url);toast("Export failed. Please try again.","error");};img.src=url;
  }
  function reset() { state={...defaults};syncInputs();renderAvatar();toast("Studio reset to its original settings."); }
  // Live editor bindings
  $("#avatarName").addEventListener("input",e=>{state.name=e.target.value;$("#previewName").textContent=state.name.trim()||"Untitled avatar";});
  $("#skinTone").addEventListener("change",e=>{state.skin=e.target.value;renderAvatar();});
  $("#hairStyle").addEventListener("change",e=>{state.hairStyle=e.target.value;renderAvatar();});
  $("#expression").addEventListener("change",e=>{state.expression=e.target.value;renderAvatar();});
  $("#accessory").addEventListener("change",e=>{state.accessory=e.target.value;renderAvatar();});
  $$(".preset-card").forEach(b=>b.addEventListener("click",()=>setPreset(b.dataset.preset)));
  $$(".swatch").forEach(b=>b.addEventListener("click",()=>{state.bg=b.dataset.color;renderAvatar();}));
  $("#customColor").addEventListener("input",e=>{state.bg=e.target.value;renderAvatar();});
  $("#randomizeTop").addEventListener("click",randomize);$("#saveTop").addEventListener("click",openSaveModal);
  $("#downloadPng").addEventListener("click",()=>exportPng());$("#downloadSvg").addEventListener("click",()=>exportSvg());
  $("#resetButton").addEventListener("click",reset);$("#confirmSave").addEventListener("click",()=>{state.name=$("#saveName").value.trim()||"Untitled avatar";$("#avatarName").value=state.name;renderAvatar();closeSaveModal();saveCurrent();});
  $("#closeSaveModal").addEventListener("click",closeSaveModal);$("#cancelSave").addEventListener("click",closeSaveModal);
  $("#saveModal").addEventListener("click",e=>{if(e.target===$("#saveModal"))closeSaveModal();});
  $("#fullscreenButton").addEventListener("click",()=>{const stage=$("#avatarStage");stage.classList.toggle("focused");$("#fullscreenButton").textContent=stage.classList.contains("focused")?"×":"⛶";});
  document.addEventListener("keydown",e=>{if(e.key==="Escape"){closeSaveModal();$("#avatarStage").classList.remove("focused");$("#fullscreenButton").textContent="⛶";}});
  $$(".nav-item").forEach(b=>b.addEventListener("click",()=>showView(b.dataset.view)));
  $("#viewGallery").addEventListener("click",()=>showView("gallery"));$("#newAvatar").addEventListener("click",()=>{reset();showView("studio");});
  $("#emptyCreate").addEventListener("click",()=>showView("studio"));$("#backToStudio").addEventListener("click",()=>showView("studio"));
  $("#clearGallery").addEventListener("click",()=>{if(saved.length&&confirm("Delete all saved avatars from this browser?")){saved=[];persist();renderGallery();toast("Your collection has been cleared.");}});
  $("#settingsClear").addEventListener("click",()=>{if(saved.length&&confirm("Delete all saved avatars from this browser?")){saved=[];persist();toast("Saved avatars cleared.");}});
  $("#themeToggle").addEventListener("click",()=>{document.body.classList.toggle("light-theme");toast(document.body.classList.contains("light-theme")?"Light theme enabled.":"Dark theme enabled.");});
  $("#mobileMenu").addEventListener("click",()=>$("#sidebar").classList.toggle("open"));
  $("#helpButton").addEventListener("click",()=>toast("Try a style preset, adjust skin tone, add an accessory, then export a PNG."));
  $("#dismissTip").addEventListener("click",()=>$(".tip-banner").remove());
  // API health check is intentionally non-blocking: the studio works even if the API is offline.
  fetch("/api/health").then(r=>r.json()).then(data=>{if(data.status!=="ok")console.warn("API health check returned an unexpected status.");}).catch(()=>console.info("API unavailable; running local editor mode."));
  updateSavedCount();syncInputs();renderAvatar();renderGallery();
})();
