import{d as C,e as O,c as f,i as A,p as x,b as E,H as N,a as U,g as z,f as J,s as K,l as M,h as Y,n as F,m as q}from"./index-BnM2kzB8.js";const v=N,g=["novice","starblade","prism","ranger"],X=[["","見習（劍）"],["starblade","星刃行者"],["prism","棱鏡術士"],["ranger","巡星獵手"]];async function _(H){const I=new URLSearchParams(location.search),T=I.get("contact"),R=I.get("haircheck")==="1";H.innerHTML=`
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
    </div>`;const t={appearance:{...C("f"),hairStyle:"long"},jobId:null,direction:"s",frame:"idle",hidden:new Set,selectedKind:"base"},s=n=>{document.getElementById("cal-status").textContent=n},h=(n,a,e,l)=>`<label>${a}<select id="${n}">${e.map(([c,i])=>`<option value="${c}" ${c===l?"selected":""}>${i}</option>`).join("")}</select></label>`;function w(){const n=t.appearance;document.getElementById("cal-controls").innerHTML=[h("cal-gender","性別",[["m","男"],["f","女"]],n.gender),h("cal-dir","方向",[["s","正面"],["se","右前"],["e","右側"],["ne","右後"],["n","背面"],["nw","左後"],["w","左側"],["sw","左前"]],t.direction),h("cal-frame","動作",[["idle","待機"],["walk","走路"],["attack","攻擊"],["cast","施法"]],t.frame),h("cal-hair","髮型",v[n.gender].map(e=>[e,e]),n.hairStyle),h("cal-haircolor","髮色",["brown","silver","violet","teal","rose"].map(e=>[e,e]),n.hairColor),h("cal-eyes","眼睛",["amber","violet","teal"].map(e=>[e,e]),n.eyes),h("cal-job","職業/武器",X,t.jobId??""),h("cal-outfit","服裝覆寫",[["","職業服裝"],...g.map(e=>[e,e])],n.outfitOverride??"")].join("");const a=(e,l)=>{document.getElementById(e).addEventListener("change",c=>{l(c.target.value),p()})};a("cal-gender",e=>{t.appearance.gender=e,v[t.appearance.gender].includes(t.appearance.hairStyle)||(t.appearance.hairStyle=v[t.appearance.gender][0]),w()}),a("cal-dir",e=>{t.direction=e}),a("cal-frame",e=>{t.frame=e}),a("cal-hair",e=>{t.appearance.hairStyle=e}),a("cal-haircolor",e=>{t.appearance.hairColor=e}),a("cal-eyes",e=>{t.appearance.eyes=e}),a("cal-job",e=>{t.jobId=e||null}),a("cal-outfit",e=>{t.appearance.outfitOverride=e||null})}function j(){const n=U(t.appearance,t.jobId,t.direction,t.frame);document.getElementById("cal-layers").innerHTML=`
      <div class="cal-layer-title">圖層（z 順序）</div>
      ${n.map(o=>`
        <label class="cal-layer ${t.selectedKind===o.kind?"selected":""}">
          <input type="checkbox" data-layer-toggle="${o.kind}" ${t.hidden.has(o.kind)?"":"checked"} />
          <button data-layer-select="${o.kind}">${o.kind}:${o.item} z${o.cal.z}</button>
        </label>`).join("")}`,document.querySelectorAll("[data-layer-toggle]").forEach(o=>{o.onchange=()=>{const d=o.dataset.layerToggle;o.checked?t.hidden.delete(d):t.hidden.add(d),p(!1)}}),document.querySelectorAll("[data-layer-select]").forEach(o=>{o.onclick=()=>{t.selectedKind=o.dataset.layerSelect,j()}});const a=n.find(o=>o.kind===t.selectedKind)??n[0];if(!a)return;t.selectedKind=a.kind;const e=M(q(t.direction)),l=t.frame==="idle"||t.frame==="walk"?t.frame:"attack",c=z(a.kind,a.item,t.appearance.gender,e,l),i=(o,d,r,m,b)=>`
      <label class="cal-slider">${d}
        <input type="range" data-cal-field="${o}" min="${r}" max="${m}" step="${b}"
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
      ${i("anchorY","anchorY",0,1,.01)}`,document.querySelectorAll("[data-cal-field]").forEach(o=>{o.oninput=()=>{const d=o.dataset.calField,r=J(a.kind,a.item,t.appearance.gender,e,l);K(r,{[d]:Number(o.value)}),o.nextElementSibling.textContent=o.value,f(),p(!1)}})}async function p(n=!0){await x(t.appearance),f();const a=E(t.appearance,t.jobId,t.direction,t.frame,.25,{}),e=document.getElementById("cal-canvas"),l=e.getContext("2d");l.fillStyle="#232f4d",l.fillRect(0,0,e.width,e.height),l.strokeStyle="rgba(160,190,255,.18)";for(let c=0;c<=e.width;c+=20)l.beginPath(),l.moveTo(c,0),l.lineTo(c,e.height),l.stroke();for(let c=0;c<=e.height;c+=20)l.beginPath(),l.moveTo(0,c),l.lineTo(e.width,c),l.stroke();l.drawImage(a,0,0),n&&j()}async function B(n){s(`產出 ${n} contact sheet 中…`);const a=[...v.m.map(r=>({gender:"m",hair:r})),...v.f.map(r=>({gender:"f",hair:r}))],e=150,l=208,c=document.createElement("canvas");c.id=`contact-sheet-${n}`,c.width=e*g.length,c.height=l*a.length;const i=c.getContext("2d");i.fillStyle="#1a2440",i.fillRect(0,0,c.width,c.height);for(const[r,m]of a.entries())for(const[b,u]of g.entries()){const $={...C(m.gender),hairStyle:m.hair},S=u==="novice"?null:u;await x($),f();const k=E($,S,n,"idle",0,{}),y=b*e,L=r*l;i.drawImage(k,y+5,L+18,140,184),i.fillStyle="#ffe9a8",i.font="11px sans-serif",i.fillText(`${m.gender} ${m.hair} ${u} ${n}`,y+6,L+13)}const o=document.getElementById("cal-contact");o.innerHTML=`<h2>全組合 contact sheet（${n}）：髮型×服裝×性別</h2>`,o.appendChild(c);const d=document.createElement("button");d.textContent=`下載 contact-sheet-${n}.png`,d.onclick=()=>{const r=document.createElement("a");r.download=`contact-sheet-${n}.png`,r.href=c.toDataURL("image/png"),r.click()},o.appendChild(d),s(`contact sheet ${n} 完成：${a.length*g.length} 格`)}async function D(){s("產出髮色×服裝對比檢查圖中…");const n=["brown","silver","violet","teal","rose"],a=[...g.map(d=>({gender:"f",hair:"long",outfit:d,direction:"s"})),...g.map(d=>({gender:"f",hair:"long",outfit:d,direction:"n"})),{gender:"m",hair:"spiky",outfit:"ranger",direction:"s"},{gender:"m",hair:"spiky",outfit:"ranger",direction:"n"},{gender:"f",hair:"twinbraid",outfit:"prism",direction:"s"},{gender:"f",hair:"twinbraid",outfit:"prism",direction:"n"}],e=150,l=208,c=document.createElement("canvas");c.id="hair-contrast-check",c.width=e*n.length,c.height=l*a.length;const i=c.getContext("2d");i.fillStyle="#1a2440",i.fillRect(0,0,c.width,c.height);for(const[d,r]of a.entries())for(const[m,b]of n.entries()){const u={...C(r.gender),hairStyle:r.hair},$=r.outfit==="novice"?null:r.outfit;await x(u),f();const S=E(u,$,r.direction,"idle"),k=m*e,y=d*l;i.drawImage(S,k+5,y+18,140,184),i.fillStyle="#ffe9a8",i.font="11px sans-serif",i.fillText(`${r.gender} ${r.hair} ${r.outfit} ${r.direction} ${b}`,k+6,y+13)}const o=document.getElementById("cal-contact");o.innerHTML="<h2>髮色×服裝對比檢查（正/背）：頭髮與披風邊界須一眼分開</h2>",o.appendChild(c),s(`髮色對比檢查完成：${a.length*n.length} 格`)}document.getElementById("cal-export-copy").onclick=async()=>{await navigator.clipboard.writeText(O()),s("校準表 JSON 已複製")},document.getElementById("cal-export-dl").onclick=()=>{const n=new Blob([O()],{type:"application/json"}),a=document.createElement("a");a.download="starshard-calibration.json",a.href=URL.createObjectURL(n),a.click(),URL.revokeObjectURL(a.href),s("校準表 JSON 已下載")},document.getElementById("cal-reset").onclick=()=>{Y(),f(),s("已重置校準覆寫"),p()},document.getElementById("cal-import-btn").onclick=()=>{const n=document.getElementById("cal-import").value,a=A(n);f(),s(`匯入 ${a.applied} 項${a.errors.length?`，錯誤：${a.errors.join("；")}`:""}`),p()},document.querySelectorAll("[data-contact]").forEach(n=>{n.onclick=()=>void B(n.dataset.contact)}),w(),await p(),T&&(t.direction=F(T),w(),await p(),await B(t.direction)),R&&await D(),s("校準工具就緒：切換組合、逐層開關、拖滑桿即時預覽")}export{_ as mountCalibrateTool};
