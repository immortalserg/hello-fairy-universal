class HelloFairyCard extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({mode: "open"});
    this.pixels = Array(400).fill("#000000");
    this.paint = "#ff0000";
  }
  setConfig(config) {
    if (!config.entity) throw new Error("Select a light entity");
    this.config = config;
    this.render();
  }
  set hass(value) {
    this._hass = value;
    if (!this.shadowRoot.querySelector("ha-card")) this.render();
    this.update();
  }
  getCardSize() { return 5; }
  static getStubConfig(hass) {
    return {entity: Object.keys(hass.states).find(k => k.startsWith("light.")) || ""};
  }
  static getConfigElement() { return document.createElement("hello-fairy-card-editor"); }
  async call(service, data = {}) {
    try {
      await this._hass.callService("light", service, {entity_id: this.config.entity, ...data});
      this.shadowRoot.querySelector(".error").textContent = "";
    } catch (e) { this.shadowRoot.querySelector(".error").textContent = e.message || String(e); }
  }
  render() {
    if (!this.config) return;
    this.shadowRoot.innerHTML = `<ha-card><style>
      :host {display:block} .body {padding:16px;display:grid;gap:14px}
      .top,.line {display:flex;align-items:center;gap:10px} .top strong {flex:1;font-size:18px}
      button,select,input {font:inherit} button,select {border:1px solid var(--divider-color);border-radius:9px;padding:9px;background:var(--card-background-color);color:var(--primary-text-color)}
      button {cursor:pointer} button:disabled,select:disabled,input:disabled {opacity:.45;cursor:default}
      select,input[type=range] {flex:1;min-width:0} input[type=range] {accent-color:var(--primary-color)}
      [hidden] {display:none!important} .meta,.error,.hint {font-size:12px;color:var(--secondary-text-color)} .error {color:var(--error-color)}
      canvas {width:100%;max-width:320px;aspect-ratio:1;image-rendering:pixelated;touch-action:none;background:#000;display:block;margin:auto}
      details summary {cursor:pointer} .on {color:var(--primary-color)} button.on {border-color:var(--primary-color);background:var(--primary-color);color:var(--text-primary-color,#fff)}
    </style><div class="body">
      <div class="top"><strong class="name"></strong><button class="power" aria-label="Power"><ha-icon icon="mdi:power"></ha-icon></button></div>
      <div class="meta"></div>
      <div class="line"><ha-icon icon="mdi:brightness-6"></ha-icon><input class="brightness" aria-label="Brightness" type="range" min="1" max="100"><span class="percent"></span></div>
      <div class="line"><label>RGB <input class="color" type="color" aria-label="Light color"></label></div>
      <div class="line scenes"><button class="prev" aria-label="Previous effect">‹</button><select class="effects" aria-label="Effect"></select><button class="next" aria-label="Next effect">›</button></div>
      <div class="line speed-row"><ha-icon icon="mdi:speedometer"></ha-icon><input class="speed" type="range" min="0" max="100" aria-label="Animation speed"><span class="speed-value"></span></div><details class="catalog"><summary>Christmas images</summary><div class="line"><div class="catalog-effects" style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px;width:100%"><button data-effect="1">Santa on reindeer</button><button data-effect="2">Snowflakes</button><button data-effect="3">Christmas stocking</button><button data-effect="4">Santa Claus</button><button data-effect="5">Christmas tree</button><button data-effect="6">Candle</button></div></div><div class="catalog-directions" hidden style="display:flex;flex-wrap:wrap;gap:4px"><button data-dir="right">→</button><button data-dir="left">←</button><button data-dir="down">↓</button><button data-dir="up">↑</button><button data-dir="flash">✧</button><button data-dir="fixed">📌</button></div><div class="line"><label>Speed</label><input class="catalog-speed" type="range" min="0" max="100" value="50"><span class="catalog-speed-value">50%</span></div><div class="line"><label>Brightness</label><input class="catalog-brightness" type="range" min="15" max="100" value="50"><span class="catalog-brightness-value">50%</span></div><p class="hint">Selected parameters; current controller image cannot yet be read after reconnect.</p></details><details class="drawing"><summary>20 × 20 · Pixel editor</summary><p class="hint">Experimental full image upload. Colors are reduced to the controller palette.</p><div class="line"><input class="brush" type="color" value="#ff0000" aria-label="Brush color"><button class="clear">Clear</button><button class="export">Export JSON</button><button class="import">Import JSON</button><button class="image-import">Import image</button><input class="image-file" type="file" accept="image/png,image/jpeg,image/webp" hidden><input class="file" type="file" accept=".json,application/json" hidden></div><canvas width="20" height="20"></canvas><button class="send-image">Send image (experimental)</button></details><details class="text-editor"><summary>Scrolling text (experimental)</summary><input class="text-message" maxlength="32" value="HELLO"><div class="line"><label>Font weight</label><button data-weight="normal" aria-pressed="true">Normal</button><button data-weight="bold" aria-pressed="false"><strong>Bold</strong></button></div><div class="text-modes" style="display:flex;flex-wrap:wrap;gap:5px"><button data-text-mode="4">→</button><button data-text-mode="3">←</button><button data-text-mode="2">↓</button><button data-text-mode="1">↑</button><button data-text-mode="5">✧</button><button data-text-mode="0">📌</button></div><label>Speed <input class="text-speed" type="range" min="0" max="100" value="50"></label><label>Text color <input class="text-color" type="color" value="#ffffff"></label><label>Background <input class="text-bg" type="color" value="#000000"></label><button class="send-text">Send text</button></details>
      <div class="error" role="alert"></div>
    </div></ha-card>`;
    const q = s => this.shadowRoot.querySelector(s);
    q(".power").onclick = () => this.call(this.state?.state === "on" ? "turn_off" : "turn_on");
    q(".brightness").oninput = e => q(".percent").textContent = e.target.value + "%";
    q(".brightness").onchange = e => this.call("turn_on", {brightness_pct: Number(e.target.value)});
    q(".color").onchange = e => {const h=e.target.value; this.call("turn_on",{rgb_color:[1,3,5].map(i=>parseInt(h.slice(i,i+2),16))});};
    q(".effects").onchange = e => {if(e.target.value) this.call("turn_on",{effect:e.target.value});};
    for(const [selector,delta] of [[".prev",-1],[".next",1]]) q(selector).onclick=()=>{
      const list=this.state?.attributes.effect_list || [];
      if(!list.length)return;
      const i=list.indexOf(this.state.attributes.effect);
      this.call("turn_on",{effect:list[i<0?(delta>0?0:list.length-1):(i+delta+list.length)%list.length]});
    };
    q(".speed").oninput=e=>q(".speed-value").textContent=e.target.value+"%";
    q(".speed").onchange=async e=>{try{await this._hass.callService("number","set_value",{entity_id:this.config.speed_entity,value:Number(e.target.value)});}catch(err){q(".error").textContent=err?.message||err?.error||JSON.stringify(err)||String(err);}};
    let direction="fixed", effect=1, textMode=0, textWeight="normal";
    let pending=Promise.resolve();
    const enqueue=(service,data)=>{
      pending=pending.catch(()=>{}).then(async()=>{
        try{await this._hass.callService("hello_fairy_universal",service,data);q(".error").textContent="";}
        catch(e){q(".error").textContent=e.message||String(e);}
      });
      return pending;
    };
    const dirs=Array.from(this.shadowRoot.querySelectorAll("[data-dir]"));
    const effects=Array.from(this.shadowRoot.querySelectorAll("[data-effect]"));
    const syncDirs=()=>{q(".catalog-directions").hidden=![3,4,5].includes(effect);dirs.forEach(b=>b.classList.toggle("on",b.dataset.dir===direction));effects.forEach(b=>b.classList.toggle("on",Number(b.dataset.effect)===effect));};
    const sendCatalog=()=>enqueue("select_image",{address:this.config.address,effect,direction,speed:Number(q(".catalog-speed").value),brightness:Number(q(".catalog-brightness").value)});
    effects.forEach(b=>b.onclick=()=>{effect=Number(b.dataset.effect);direction="fixed";syncDirs();sendCatalog();});
    dirs.forEach(b=>b.onclick=()=>{direction=b.dataset.dir;syncDirs();sendCatalog();});
    for(const key of ["speed","brightness"]){q(".catalog-"+key).oninput=e=>q(".catalog-"+key+"-value").textContent=e.target.value+"%";q(".catalog-"+key).onchange=sendCatalog;}
    syncDirs();
    const textModes=Array.from(this.shadowRoot.querySelectorAll("[data-text-mode]"));
    const syncText=()=>textModes.forEach(b=>b.classList.toggle("on",Number(b.dataset.textMode)===textMode));
    textModes.forEach(b=>b.onclick=()=>{textMode=Number(b.dataset.textMode);syncText();q(".send-text").onclick();});
    syncText();
    const weights=Array.from(this.shadowRoot.querySelectorAll("[data-weight]"));
    const syncWeight=()=>weights.forEach(b=>{const active=b.dataset.weight===textWeight;b.classList.toggle("on",active);b.setAttribute("aria-pressed",String(active));});
    weights.forEach(b=>b.onclick=()=>{textWeight=b.dataset.weight;syncWeight();q(".send-text").onclick();});
    syncWeight();
    for(const key of [".text-speed",".text-color",".text-bg"])q(key).onchange=()=>q(".send-text").onclick();
    q(".brush").oninput=e=>this.paint=e.target.value;
    q(".clear").onclick=()=>{this.pixels.fill("#000000");this.draw();};
    q(".export").onclick=()=>{
      const url=URL.createObjectURL(new Blob([JSON.stringify({width:20,height:20,pixels:this.pixels})],{type:"application/json"}));
      const a=document.createElement("a");a.href=url;a.download="hello-fairy-pattern.json";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
    };
    q(".import").onclick=()=>q(".file").click();
    q(".file").onchange=async e=>{
      try {
        const file=e.target.files[0]; if(!file)return;
        if(file.size>32768)throw new Error("Pattern file too large");
        const pattern=JSON.parse(await file.text());
        if(pattern.width!==20||pattern.height!==20||!Array.isArray(pattern.pixels)||pattern.pixels.length!==400||!pattern.pixels.every(c=>typeof c==="string"&&/^#[0-9a-f]{6}$/i.test(c)))throw new Error("Expected 400 RGB pixels in a 20×20 pattern");
        this.pixels=pattern.pixels.slice();this.draw();q(".error").textContent="";
      }catch(err){q(".error").textContent=String(err);}finally{e.target.value="";}
    };
    q(".image-import").onclick=()=>q(".image-file").click();
    q(".image-file").onchange=async e=>{
      let bitmap;
      try {
        const file=e.target.files[0];if(!file)return;
        if(file.size>20*1024*1024)throw new Error("Image exceeds 20 MB");
        bitmap=await createImageBitmap(file);
        const c=document.createElement("canvas");c.width=c.height=20;
        const ctx=c.getContext("2d");ctx.fillStyle="#000";ctx.fillRect(0,0,20,20);
        const scale=Math.min(20/bitmap.width,20/bitmap.height);
        const w=bitmap.width*scale,h=bitmap.height*scale;
        ctx.drawImage(bitmap,(20-w)/2,(20-h)/2,w,h);
        const data=ctx.getImageData(0,0,20,20).data;
        this.pixels=Array.from({length:400},(_,i)=>"#"+[0,1,2].map(j=>data[i*4+j].toString(16).padStart(2,"0")).join(""));
        this.draw();q(".error").textContent="";
      }catch(err){q(".error").textContent=String(err);}finally{bitmap?.close();e.target.value="";}
    };
    q(".send-text").onclick=async()=>{
      const address=this.config.address;
      const button=q(".send-text");
      try{
        const canvas=document.createElement("canvas");canvas.width=16;canvas.height=16;
        const ctx=canvas.getContext("2d",{willReadFrequently:true});
        const glyphs=Array.from(q(".text-message").value).map(ch=>{
          ctx.clearRect(0,0,16,16);ctx.font=textWeight+" 15px sans-serif";ctx.textAlign="center";ctx.textBaseline="middle";ctx.fillStyle="#fff";ctx.fillText(ch,8,8,16);
          const data=ctx.getImageData(0,0,16,16).data;let out="";
          for(let x=0;x<16;x++){let bits=0;for(let y=0;y<16;y++)if(data[(y*16+x)*4+3]>=128)bits|=1<<(15-y);out+=bits.toString(16).padStart(4,"0");}return out;
        });
        const palette=hex=>{const [r,g,b]=[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16));const hi=Math.max(r,g,b),lo=Math.min(r,g,b),d=hi-lo;if(hi<26)return 254;if(d/hi<.15)return 255;let h=hi===r?(g-b)/d:hi===g?2+(b-r)/d:4+(r-g)/d;return Math.round(((h+6)%6)*30)%180;};
        await enqueue("show_text",{address,glyphs,mode:textMode,speed:Number(q(".text-speed").value),brightness:Math.max(15,Number(q(".brightness").value)||100),foreground:palette(q(".text-color").value),background:palette(q(".text-bg").value)});

      }catch(err){q(".error").textContent=err?.message||String(err);}finally{}
    };
    q(".send-image").onclick=async()=>{
      const address=this.config.address;
      if(!address){q(".error").textContent="Set Bluetooth address in card settings";return;}
      const button=q(".send-image");button.disabled=true;button.textContent="Sending…";
      try{await this._hass.callService("hello_fairy_universal","preview_image",{address,pixels:this.pixels.slice(),brightness:Math.max(15,Number(q(".brightness").value)||100),experimental_confirmation:true});q(".error").textContent="Transfer completed; check curtain.";}
      catch(err){q(".error").textContent=String(err);}
      finally{button.disabled=false;button.textContent="Send image (experimental)";}
    };
    const canvas=q("canvas");
    const paint=e=>{const rect=canvas.getBoundingClientRect();const x=Math.floor((e.clientX-rect.left)*20/rect.width),y=Math.floor((e.clientY-rect.top)*20/rect.height);if(x>=0&&x<20&&y>=0&&y<20){this.pixels[y*20+x]=this.paint;this.draw();}};
    canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);paint(e);};
    canvas.onpointermove=e=>{if(canvas.hasPointerCapture(e.pointerId))paint(e);};
    this.draw();this.update();
  }
  draw() {
    const ctx=this.shadowRoot.querySelector("canvas")?.getContext("2d");
    if(!ctx)return;
    this.pixels.forEach((color,i)=>{ctx.fillStyle=color;ctx.fillRect(i%20,Math.floor(i/20),1,1);});
  }
  update() {
    if(!this.config||!this._hass||!this.shadowRoot.querySelector("ha-card"))return;
    const q=s=>this.shadowRoot.querySelector(s);
    const state=this.state=this._hass.states[this.config.entity];
    const a=state?.attributes||{};
    const available=!!state&&!["unknown","unavailable"].includes(state.state);
    q(".name").textContent=this.config.name||a.friendly_name||this.config.entity;
    const meta=[a.model,a.firmware,a.matrix_dimensions].filter(Boolean);
    for(const key of ["model_entity","firmware_entity","matrix_entity"]){const v=this._hass.states[this.config[key]]?.state;if(v&&!["unknown","unavailable"].includes(v))meta.push(v);}
    q(".meta").textContent=available?[...new Set(meta)].join(" · "):"Unavailable";
    q(".power").classList.toggle("on",state?.state==="on");
    q(".power").setAttribute("aria-pressed",String(state?.state==="on"));
    const pct=Math.round((a.brightness??255)*100/255);
    if(this.shadowRoot.activeElement!==q(".brightness")){q(".brightness").value=pct;q(".percent").textContent=pct+"%";}
    if(Array.isArray(a.rgb_color)&&this.shadowRoot.activeElement!==q(".color"))q(".color").value="#"+a.rgb_color.map(v=>Math.round(v).toString(16).padStart(2,"0")).join("");
    const list=Array.isArray(a.effect_list)?a.effect_list:[];
    const select=q(".effects");
    const signature=JSON.stringify(list);
    if(select.dataset.signature!==signature){select.replaceChildren(new Option("Select effect",""),...list.map(v=>new Option(v,v)));select.dataset.signature=signature;}
    select.value=list.includes(a.effect)?a.effect:"";
    q(".scenes").hidden=!list.length;
    const speed=this._hass.states[this.config.speed_entity];
    q(".speed-row").hidden=!speed||!Number.isFinite(Number(speed.state));
    if(speed&&this.shadowRoot.activeElement!==q(".speed")){q(".speed").value=Number(speed.state);q(".speed-value").textContent=speed.state+"%";}
    q(".speed").disabled=!available||q(".speed-row").hidden;
    q(".catalog").hidden=!(a.firmware==="4.7.2"&&a.matrix_dimensions==="20×20"&&this.config.address);
    q(".drawing").hidden=!(this.config.matrix_editor===true || a.matrix_dimensions==="20×20" || this._hass.states[this.config.matrix_entity]?.state==="20×20");
    for(const s of [".power",".brightness",".color",".effects",".prev",".next"])q(s).disabled=!available;
  }
}
class HelloFairyCardEditor extends HTMLElement {
  setConfig(config){this.config=config;this.render();}
  set hass(hass){this._hass=hass;this.render();}
  render(){
    if(!this.config||!this._hass)return;
    if(!this.form){
      this.form=document.createElement("ha-form");
      this.form.addEventListener("value-changed",e=>{this.config=e.detail.value;this.dispatchEvent(new CustomEvent("config-changed",{detail:{config:this.config},bubbles:true,composed:true}));});
      this.append(this.form);
    }
    this.form.hass=this._hass;
    this.form.schema=[{name:"entity",required:true,selector:{entity:{domain:"light"}}},{name:"name",selector:{text:{}}},...["model_entity","firmware_entity","matrix_entity"].map(name=>({name,selector:{entity:{domain:"sensor"}}})),{name:"speed_entity",selector:{entity:{domain:"number"}}},{name:"matrix_editor",selector:{boolean:{}}},{name:"address",selector:{text:{}}}];
    this.form.data=this.config;
    this.form.computeLabel=s=>({entity:"Light",name:"Card title",model_entity:"Model sensor",firmware_entity:"Firmware sensor",matrix_entity:"Matrix sensor",speed_entity:"Animation speed",matrix_editor:"Show 20×20 local editor",address:"Bluetooth address"})[s.name];
  }
}
if(!customElements.get("hello-fairy-card"))customElements.define("hello-fairy-card",HelloFairyCard);
if(!customElements.get("hello-fairy-card-editor"))customElements.define("hello-fairy-card-editor",HelloFairyCardEditor);
window.customCards=window.customCards||[];
if(!window.customCards.some(c=>c.type==="hello-fairy-card"))window.customCards.push({type:"hello-fairy-card",name:"Hello Fairy Universal",description:"Light and curtain controls with local pixel editor",preview:true});
