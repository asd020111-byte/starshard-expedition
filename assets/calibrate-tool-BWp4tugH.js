import{d as C,e as O,c as A,a as g,i as K,p as x,b as E,H as N,f as U,g as z,h as J,s as M,l as Y,n as F,m as q}from"./index-CsYIG6aM.js";const $=N,b=["novice","starblade","prism","ranger"],X=[["","見習（劍）"],["starblade","星刃行者"],["prism","棱鏡術士"],["ranger","巡星獵手"]];async function _(H){const I=new URLSearchParams(location.search),j=I.get("contact"),R=I.get("haircheck")==="1";H.innerHTML=`
    <div class="cal-tool">
      <h1>紙娃娃校準工具</h1>
      <div class="cal-controls" id="cal-controls"></div>
      <div class="cal-stage">
        <canvas id="cal-canvas" width="400" height="368"></canvas>
        <div class="cal-side">
          <div id="cal-layers"></div>
          <div id="cal-sliders"></div>
          <div class="cal-actions">
            <button id="cal-export-copy">複製校準表 JSON</button>
            <button id="cal-export-dl">下載校準表 JSON</button>
            <button id="cal-reset">重置覆寫</button>
          </div>
          <textarea id="cal-import" rows="4" placeholder="貼上校準表 JSON 後按匯入"></textarea>
          <button id="cal-import-btn">匯入校準表</button>
          <div class="cal-actions">
            <button data-contact="s">Contact sheet 正面</button>
            <button data-contact="se">Contact sheet 右前</button>
            <button data-contact="e">Contact sheet 側面</button>
            <button data-contact="ne">Contact sheet 右後</button>
            <button data-contact="n">Contact sheet 背面</button>
            <button data-contact="nw">Contact sheet 左後</button>
            <button data-contact="w">Contact sheet 左側</button>
            <button data-contact="sw">Contact sheet 左前</button>
          </div>
          <p id="cal-status" class="cal-status"></p>
        </div>
      </div>
      <div id="cal-contact"></div>
    </div>`;const t={appearance:{...C("f"),hairStyle:"long"},jobId:null,direction:"s",frame:"idle",hidden:new Set,selectedKind:"base"},s=n=>{document.getElementById("cal-status").textContent=n},h=(n,a,e,l)=>`<label>${a}<select id="${n}">${e.map(([c,i])=>`<option value="${c}" ${c===l?"selected":""}>${i}</option>`).join("")}</select></label>`;function S(){const n=t.appearance;document.getElementById("cal-controls").innerHTML=[h("cal-gender","性別",[["m","男"],["f","女"]],n.gender),h("cal-dir","方向",[["s","正面"],["se","右前"],["e","右側"],["ne","右後"],["n","背面"],["nw","左後"],["w","左側"],["sw","左前"]],t.direction),h("cal-frame","動作",[["idle","待機"],["walk","走路"],["attack","攻擊"],["cast","施法"]],t.frame),h("cal-hair","髮型",$[n.gender].map(e=>[e,e]),n.hairStyle),h("cal-haircolor","髮色",["brown","silver","violet","teal","rose"].map(e=>[e,e]),n.hairColor),h("cal-eyes","眼睛",["amber","violet","teal"].map(e=>[e,e]),n.eyes),h("cal-job","職業/武器",X,t.jobId??""),h("cal-outfit","服裝覆寫",[["","職業服裝"],...b.map(e=>[e,e])],n.outfitOverride??"")].join("");const a=(e,l)=>{document.getElementById(e).addEventListener("change",c=>{l(c.target.value),p()})};a("cal-gender",e=>{t.appearance.gender=e,$[t.appearance.gender].includes(t.appearance.hairStyle)||(t.appearance.hairStyle=$[t.appearance.gender][0]),S()}),a("cal-dir",e=>{t.direction=e}),a("cal-frame",e=>{t.frame=e}),a("cal-hair",e=>{t.appearance.hairStyle=e}),a("cal-haircolor",e=>{t.appearance.hairColor=e}),a("cal-eyes",e=>{t.appearance.eyes=e}),a("cal-job",e=>{t.jobId=e||null}),a("cal-outfit",e=>{t.appearance.outfitOverride=e||null})}function T(){const n=U(t.appearance,t.jobId,t.direction,t.frame);document.getElementById("cal-layers").innerHTML=`
      <div class="cal-layer-title">圖層（z 順序）</div>
      ${n.map(o=>`
        <label class="cal-layer ${t.selectedKind===o.kind?"selected":""}">
          <input type="checkbox" data-layer-toggle="${o.kind}" ${t.hidden.has(o.kind)?"":"checked"} />
          <button data-layer-select="${o.kind}">${o.kind}:${o.item} z${o.cal.z}</button>
        </label>`).join("")}`,document.querySelectorAll("[data-layer-toggle]").forEach(o=>{o.onchange=()=>{const d=o.dataset.layerToggle;o.checked?t.hidden.delete(d):t.hidden.add(d),p(!1)}}),document.querySelectorAll("[data-layer-select]").forEach(o=>{o.onclick=()=>{t.selectedKind=o.dataset.layerSelect,T()}});const a=n.find(o=>o.kind===t.selectedKind)??n[0];if(!a)return;t.selectedKind=a.kind;const e=Y(q(t.direction)),l=t.frame==="cast"?"attack":t.frame,c=z(a.kind,a.item,t.appearance.gender,e,l),i=(o,d,r,u,m)=>`
      <label class="cal-slider">${d}
        <input type="range" data-cal-field="${o}" min="${r}" max="${u}" step="${m}"
          value="${c[o]}" />
        <output>${c[o]}</output></label>`;document.getElementById("cal-sliders").innerHTML=`
      <div class="cal-layer-title">校準 ${a.kind}:${a.item}
        （${t.appearance.gender}/${t.direction}/${t.frame}）</div>
      ${i("offsetX","offsetX",-80,80,1)}
      ${i("offsetY","offsetY",-40,368,1)}
      ${i("scale","scale",.5,1.6,.01)}
      ${i("z","z-order",0,99,1)}
      ${i("rotation","rotation°",-180,180,1)}
      ${i("anchorX","anchorX",0,1,.01)}
      ${i("anchorY","anchorY",0,1,.01)}`,document.querySelectorAll("[data-cal-field]").forEach(o=>{o.oninput=()=>{const d=o.dataset.calField,r=J(a.kind,a.item,t.appearance.gender,e,l);M(r,{[d]:Number(o.value)}),o.nextElementSibling.textContent=o.value,g(),p(!1)}})}async function p(n=!0){await x(t.appearance,t.jobId),g();const a=E(t.appearance,t.jobId,t.direction,t.frame,.25,{hiddenKinds:t.hidden,guides:!0}),e=document.getElementById("cal-canvas"),l=e.getContext("2d");l.fillStyle="#232f4d",l.fillRect(0,0,e.width,e.height),l.strokeStyle="rgba(160,190,255,.18)";for(let c=0;c<=e.width;c+=20)l.beginPath(),l.moveTo(c,0),l.lineTo(c,e.height),l.stroke();for(let c=0;c<=e.height;c+=20)l.beginPath(),l.moveTo(0,c),l.lineTo(e.width,c),l.stroke();l.drawImage(a,0,0),n&&T()}async function B(n){s(`產出 ${n} contact sheet 中…`);const a=[...$.m.map(r=>({gender:"m",hair:r})),...$.f.map(r=>({gender:"f",hair:r}))],e=150,l=208,c=document.createElement("canvas");c.id=`contact-sheet-${n}`,c.width=e*b.length,c.height=l*a.length;const i=c.getContext("2d");i.fillStyle="#1a2440",i.fillRect(0,0,c.width,c.height);for(const[r,u]of a.entries())for(const[m,f]of b.entries()){const y={...C(u.gender),hairStyle:u.hair},k=f==="novice"?null:f;await x(y,k),g();const w=E(y,k,n,"idle",0,{guides:!0}),v=m*e,L=r*l;i.drawImage(w,v+5,L+18,140,184),i.fillStyle="#ffe9a8",i.font="11px sans-serif",i.fillText(`${u.gender} ${u.hair} ${f} ${n}`,v+6,L+13)}const o=document.getElementById("cal-contact");o.innerHTML=`<h2>全組合 contact sheet（${n}）：髮型×服裝×性別</h2>`,o.appendChild(c);const d=document.createElement("button");d.textContent=`下載 contact-sheet-${n}.png`,d.onclick=()=>{const r=document.createElement("a");r.download=`contact-sheet-${n}.png`,r.href=c.toDataURL("image/png"),r.click()},o.appendChild(d),s(`contact sheet ${n} 完成：${a.length*b.length} 格`)}async function D(){s("產出髮色×服裝對比檢查圖中…");const n=["brown","silver","violet","teal","rose"],a=[...b.map(d=>({gender:"f",hair:"long",outfit:d,direction:"s"})),...b.map(d=>({gender:"f",hair:"long",outfit:d,direction:"n"})),{gender:"m",hair:"spiky",outfit:"ranger",direction:"s"},{gender:"m",hair:"spiky",outfit:"ranger",direction:"n"},{gender:"f",hair:"twinbraid",outfit:"prism",direction:"s"},{gender:"f",hair:"twinbraid",outfit:"prism",direction:"n"}],e=150,l=208,c=document.createElement("canvas");c.id="hair-contrast-check",c.width=e*n.length,c.height=l*a.length;const i=c.getContext("2d");i.fillStyle="#1a2440",i.fillRect(0,0,c.width,c.height);for(const[d,r]of a.entries())for(const[u,m]of n.entries()){const f={...C(r.gender),hairStyle:r.hair,hairColor:m},y=r.outfit==="novice"?null:r.outfit;await x(f,y),g();const k=E(f,y,r.direction,"idle"),w=u*e,v=d*l;i.drawImage(k,w+5,v+18,140,184),i.fillStyle="#ffe9a8",i.font="11px sans-serif",i.fillText(`${r.gender} ${r.hair} ${r.outfit} ${r.direction} ${m}`,w+6,v+13)}const o=document.getElementById("cal-contact");o.innerHTML="<h2>髮色×服裝對比檢查（正/背）：頭髮與披風邊界須一眼分開</h2>",o.appendChild(c),s(`髮色對比檢查完成：${a.length*n.length} 格`)}document.getElementById("cal-export-copy").onclick=async()=>{await navigator.clipboard.writeText(O()),s("校準表 JSON 已複製")},document.getElementById("cal-export-dl").onclick=()=>{const n=new Blob([O()],{type:"application/json"}),a=document.createElement("a");a.download="starshard-calibration.json",a.href=URL.createObjectURL(n),a.click(),URL.revokeObjectURL(a.href),s("校準表 JSON 已下載")},document.getElementById("cal-reset").onclick=()=>{A(),g(),s("已重置校準覆寫"),p()},document.getElementById("cal-import-btn").onclick=()=>{const n=document.getElementById("cal-import").value,a=K(n);g(),s(`匯入 ${a.applied} 項${a.errors.length?`，錯誤：${a.errors.join("；")}`:""}`),p()},document.querySelectorAll("[data-contact]").forEach(n=>{n.onclick=()=>void B(n.dataset.contact)}),S(),await p(),j&&(t.direction=F(j),S(),await p(),await B(t.direction)),R&&await D(),s("校準工具就緒：切換組合、逐層開關、拖滑桿即時預覽")}export{_ as mountCalibrateTool};
