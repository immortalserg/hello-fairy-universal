const HF_IMAGE_CATALOG = [{"key":"1:1","group":1,"effect":1,"category":"Christmas","name":"Santa on reindeer","frames":2},{"key":"1:2","group":1,"effect":2,"category":"Christmas","name":"Snowflakes","frames":2},{"key":"1:3","group":1,"effect":3,"category":"Christmas","name":"Christmas stocking","frames":1},{"key":"1:4","group":1,"effect":4,"category":"Christmas","name":"Santa Claus","frames":1},{"key":"1:5","group":1,"effect":5,"category":"Christmas","name":"Christmas tree","frames":1},{"key":"1:6","group":1,"effect":6,"category":"Christmas","name":"Candle","frames":4},{"key":"2:1","group":2,"effect":1,"category":"Halloween","name":"Solid pumpkin","frames":2},{"key":"2:2","group":2,"effect":2,"category":"Halloween","name":"Hollow pumpkin","frames":2},{"key":"2:3","group":2,"effect":3,"category":"Halloween","name":"Spider","frames":1},{"key":"2:4","group":2,"effect":4,"category":"Halloween","name":"Green ghost","frames":3},{"key":"2:5","group":2,"effect":5,"category":"Halloween","name":"White ghost","frames":2},{"key":"2:6","group":2,"effect":6,"category":"Halloween","name":"Cat","frames":1},{"key":"3:1","group":3,"effect":1,"category":"Easter","name":"Eggs","frames":4},{"key":"3:2","group":3,"effect":2,"category":"Easter","name":"Easter egg","frames":1},{"key":"3:3","group":3,"effect":3,"category":"Easter","name":"Jesus","frames":5},{"key":"3:4","group":3,"effect":4,"category":"Easter","name":"Egg basket","frames":3},{"key":"3:5","group":3,"effect":5,"category":"Easter","name":"Jesus 2","frames":2},{"key":"4:1","group":4,"effect":1,"category":"Valentine","name":"Rose","frames":1},{"key":"4:2","group":4,"effect":2,"category":"Valentine","name":"Rising heart","frames":2},{"key":"4:3","group":4,"effect":3,"category":"Valentine","name":"Rotating heart","frames":8},{"key":"4:4","group":4,"effect":4,"category":"Valentine","name":"Juggling hearts","frames":5},{"key":"4:5","group":4,"effect":5,"category":"Valentine","name":"Heart arrow","frames":5},{"key":"5:1","group":5,"effect":1,"category":"Thanksgiving","name":"Turkey 3","frames":1},{"key":"5:2","group":5,"effect":2,"category":"Thanksgiving","name":"Turkey 2","frames":1},{"key":"5:3","group":5,"effect":3,"category":"Thanksgiving","name":"Turkey 4","frames":4},{"key":"5:4","group":5,"effect":4,"category":"Thanksgiving","name":"Turkey 5","frames":4},{"key":"5:5","group":5,"effect":5,"category":"Thanksgiving","name":"Turkey","frames":1},{"key":"6:1","group":6,"effect":1,"category":"St Patrick","name":"Clover","frames":1},{"key":"6:2","group":6,"effect":2,"category":"St Patrick","name":"Clover and pipe","frames":1},{"key":"6:3","group":6,"effect":3,"category":"St Patrick","name":"Clover and beer","frames":1},{"key":"6:4","group":6,"effect":4,"category":"St Patrick","name":"Animated clover","frames":4},{"key":"6:5","group":6,"effect":5,"category":"St Patrick","name":"Animated beer","frames":4},{"key":"7:1","group":7,"effect":1,"category":"Flags","name":"USA","frames":1},{"key":"7:3","group":7,"effect":3,"category":"Flags","name":"France","frames":1},{"key":"7:4","group":7,"effect":4,"category":"Flags","name":"Australia","frames":1},{"key":"7:5","group":7,"effect":5,"category":"Flags","name":"Germany","frames":1},{"key":"7:6","group":7,"effect":6,"category":"Flags","name":"Canada","frames":1},{"key":"7:7","group":7,"effect":7,"category":"Flags","name":"Spain","frames":1},{"key":"7:8","group":7,"effect":8,"category":"Flags","name":"England","frames":1},{"key":"7:9","group":7,"effect":9,"category":"Flags","name":"Mexico","frames":1},{"key":"7:10","group":7,"effect":10,"category":"Flags","name":"Japan","frames":1},{"key":"8:1","group":8,"effect":1,"category":"Carnival","name":"Mask","frames":1},{"key":"8:2","group":8,"effect":2,"category":"Carnival","name":"Balloon","frames":1},{"key":"8:3","group":8,"effect":3,"category":"Carnival","name":"Clown","frames":3},{"key":"8:4","group":8,"effect":4,"category":"Carnival","name":"Colorful clown","frames":2},{"key":"8:5","group":8,"effect":5,"category":"Carnival","name":"Clown head","frames":2},{"key":"8:6","group":8,"effect":6,"category":"Carnival","name":"Rising balloon","frames":4},{"key":"9:1","group":9,"effect":1,"category":"Ramadan","name":"Ramadan","frames":1},{"key":"9:2","group":9,"effect":2,"category":"Ramadan","name":"Ramadan 2","frames":1},{"key":"9:3","group":9,"effect":3,"category":"Ramadan","name":"Ramadan 3","frames":1},{"key":"9:4","group":9,"effect":4,"category":"Ramadan","name":"Mosque","frames":5},{"key":"10:1","group":10,"effect":1,"category":"Parents","name":"Mother","frames":1},{"key":"10:2","group":10,"effect":2,"category":"Parents","name":"Superman father","frames":1},{"key":"10:3","group":10,"effect":3,"category":"Parents","name":"Father","frames":1},{"key":"10:4","group":10,"effect":4,"category":"Parents","name":"Mother 2","frames":1},{"key":"10:5","group":10,"effect":5,"category":"Parents","name":"Father and son","frames":6},{"key":"11:1","group":11,"effect":1,"category":"Parents 2","name":"Mother","frames":1},{"key":"11:2","group":11,"effect":2,"category":"Parents 2","name":"Superman father","frames":1},{"key":"11:3","group":11,"effect":3,"category":"Parents 2","name":"Father","frames":1},{"key":"11:4","group":11,"effect":4,"category":"Parents 2","name":"Mother 2","frames":1},{"key":"11:5","group":11,"effect":5,"category":"Parents 2","name":"Father and son","frames":6},{"key":"12:1","group":12,"effect":1,"category":"Animals","name":"Dinosaur","frames":4},{"key":"12:2","group":12,"effect":2,"category":"Animals","name":"Rabbit","frames":1},{"key":"12:3","group":12,"effect":3,"category":"Animals","name":"Elephant","frames":1},{"key":"12:4","group":12,"effect":4,"category":"Animals","name":"Reindeer","frames":1},{"key":"13:1","group":13,"effect":1,"category":"Science","name":"Einstein","frames":2},{"key":"13:2","group":13,"effect":2,"category":"Science","name":"Astronaut","frames":3},{"key":"13:3","group":13,"effect":3,"category":"Science","name":"Rocket","frames":1},{"key":"13:5","group":13,"effect":5,"category":"Science","name":"Semicircle","frames":2},{"key":"13:6","group":13,"effect":6,"category":"Science","name":"Vertical gradient","frames":2},{"key":"13:7","group":13,"effect":7,"category":"Science","name":"Colorful fall","frames":2},{"key":"13:8","group":13,"effect":8,"category":"Science","name":"White flash","frames":2},{"key":"13:9","group":13,"effect":9,"category":"Science","name":"Random colors","frames":3},{"key":"13:10","group":13,"effect":10,"category":"Science","name":"Color repetition","frames":3},{"key":"13:11","group":13,"effect":11,"category":"Science","name":"Rectangle","frames":4},{"key":"13:12","group":13,"effect":12,"category":"Science","name":"Diamond","frames":3},{"key":"13:13","group":13,"effect":13,"category":"Science","name":"Circle","frames":3},{"key":"13:14","group":13,"effect":14,"category":"Science","name":"Diamond 2","frames":3},{"key":"13:15","group":13,"effect":15,"category":"Science","name":"Columns","frames":3},{"key":"13:16","group":13,"effect":16,"category":"Science","name":"Triangle","frames":3},{"key":"13:17","group":13,"effect":17,"category":"Science","name":"Staggered movement","frames":3},{"key":"13:18","group":13,"effect":18,"category":"Science","name":"Four intervals","frames":2},{"key":"13:20","group":13,"effect":20,"category":"Science","name":"Countdown","frames":5},{"key":"13:21","group":13,"effect":21,"category":"Science","name":"Heart zoom","frames":4},{"key":"13:22","group":13,"effect":22,"category":"Science","name":"Diamond colors","frames":10},{"key":"13:23","group":13,"effect":23,"category":"Science","name":"Falling blocks","frames":3},{"key":"13:24","group":13,"effect":24,"category":"Science","name":"Changing square","frames":6},{"key":"13:25","group":13,"effect":25,"category":"Science","name":"Star map","frames":4},{"key":"13:26","group":13,"effect":26,"category":"Science","name":"Windmill","frames":14},{"key":"13:27","group":13,"effect":27,"category":"Science","name":"Star map 2","frames":6},{"key":"13:28","group":13,"effect":28,"category":"Science","name":"Sky man","frames":5},{"key":"14:1","group":14,"effect":1,"category":"Fireworks","name":"Countdown","frames":6},{"key":"14:2","group":14,"effect":2,"category":"Fireworks","name":"Fireworks","frames":2},{"key":"14:3","group":14,"effect":3,"category":"Fireworks","name":"Fireworks 2","frames":2},{"key":"14:4","group":14,"effect":4,"category":"Fireworks","name":"Fireworks 3","frames":15},{"key":"14:5","group":14,"effect":5,"category":"Fireworks","name":"Salute","frames":4},{"key":"14:6","group":14,"effect":6,"category":"Fireworks","name":"Flame","frames":6},{"key":"14:7","group":14,"effect":7,"category":"Fireworks","name":"RGB","frames":2},{"key":"14:8","group":14,"effect":8,"category":"Fireworks","name":"Eight colors","frames":2},{"key":"15:1","group":15,"effect":1,"category":"Shops","name":"Yellow man","frames":4},{"key":"15:2","group":15,"effect":2,"category":"Shops","name":"Shopping bag","frames":1},{"key":"15:3","group":15,"effect":3,"category":"Shops","name":"Trademark","frames":1},{"key":"15:4","group":15,"effect":4,"category":"Shops","name":"Picture","frames":1},{"key":"15:5","group":15,"effect":5,"category":"Shops","name":"Small ball","frames":2},{"key":"15:6","group":15,"effect":6,"category":"Shops","name":"Snake","frames":2},{"key":"15:7","group":15,"effect":7,"category":"Shops","name":"Dollar","frames":1}];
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
    this.galleryGroup=null;
    this.loadPreviews();
    this.render();
  }
  set hass(value) {
    this._hass = value;
    if (!this.shadowRoot.querySelector("ha-card")) this.render();
    this.update();
  }
  async loadPreviews(){
    try{const response=await fetch("/hello_fairy_universal/hello-fairy-previews.json?v=0.1.26");if(!response.ok)return;const data=await response.json();this.previews=Object.fromEntries(Object.entries(data).filter(([key,frames])=>/^\d+:\d+$/.test(key)&&Array.isArray(frames)&&frames.length<=32&&frames.every(f=>typeof f==="string"&&/^[0-9a-f]{2400}$/i.test(f))));this.shadowRoot.querySelector(".gallery-grid")?.removeAttribute("data-signature");this.update();}catch(e){}
  }
  disconnectedCallback(){clearInterval(this.previewTimer);this.shadowRoot.querySelector(".gallery-grid")?.removeAttribute("data-signature");}
  connectedCallback(){this.update();}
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
      .catalog-directions button,.text-modes button {min-width:0;padding:9px 0;width:100%} .font-weight button {flex:1;min-width:0} .gallery-grid {display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px} .gallery-grid button {display:grid;justify-items:center;align-content:center;gap:6px;min-height:90px;min-width:0;overflow-wrap:anywhere} .gallery-grid .symbol {font-size:36px;line-height:1.2} button {cursor:pointer} button:disabled,select:disabled,input:disabled {opacity:.45;cursor:default}
      select,input[type=range] {flex:1;min-width:0} input[type=range] {accent-color:var(--primary-color)}
      [hidden] {display:none!important} .meta,.error,.hint {font-size:12px;color:var(--secondary-text-color)} .error {color:var(--error-color)}
      canvas {width:100%;max-width:320px;aspect-ratio:1;image-rendering:pixelated;touch-action:none;background:#000;display:block;margin:auto}
      details summary {cursor:pointer} .on {color:var(--primary-color)} button.on {border-color:var(--primary-color);background:var(--primary-color);color:var(--text-primary-color,#fff)}
    </style><div class="body">
      <div class="top"><strong class="name"></strong><button class="power" aria-label="Power"><ha-icon icon="mdi:power"></ha-icon></button></div>
      <div class="meta"></div>
      <div class="line"><ha-icon icon="mdi:brightness-6"></ha-icon><input class="brightness" aria-label="Brightness" type="range" min="1" max="100"><span class="percent"></span></div>
      <div class="line"><label>RGB <input class="color" type="color" aria-label="Light color"></label></div>
      <div class="gallery" hidden><div class="line gallery-nav" hidden><button class="gallery-back">‹</button><strong class="gallery-title"></strong></div><div class="gallery-grid"></div></div>
      <div class="line scenes"><button class="prev" aria-label="Previous effect">‹</button><select class="effects" aria-label="Effect"></select><button class="next" aria-label="Next effect">›</button></div>
      <div class="line speed-row"><ha-icon icon="mdi:speedometer"></ha-icon><input class="speed" type="range" min="0" max="100" aria-label="Animation speed" value="50"><span class="speed-value">50%</span></div><div class="catalog-directions" hidden style="display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:4px;width:100%"><button data-dir="right">→</button><button data-dir="left">←</button><button data-dir="down">↓</button><button data-dir="up">↑</button><button data-dir="flash">✧</button><button data-dir="fixed">📌</button></div><details class="drawing"><summary>20 × 20 · Pixel editor</summary><p class="hint">Experimental full image upload. Colors are reduced to the controller palette.</p><div class="line"><input class="brush" type="color" value="#ff0000" aria-label="Brush color"><button class="clear">Clear</button><button class="export">Export JSON</button><button class="import">Import JSON</button><button class="image-import">Import image</button><input class="image-file" type="file" accept="image/png,image/jpeg,image/webp" hidden><input class="file" type="file" accept=".json,application/json" hidden></div><canvas width="20" height="20"></canvas><button class="send-image">Send image (experimental)</button></details><details class="text-editor"><summary>Scrolling text (experimental)</summary><input class="text-message" maxlength="32" value="HELLO"><div class="line font-weight"><button data-weight="normal" aria-pressed="true">Normal</button><button data-weight="bold" aria-pressed="false"><strong>Bold</strong></button></div><div class="text-modes" style="display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:5px;width:100%"><button data-text-mode="4">→</button><button data-text-mode="3">←</button><button data-text-mode="2">↓</button><button data-text-mode="1">↑</button><button data-text-mode="5">✧</button><button data-text-mode="0">📌</button></div><label>Speed <input class="text-speed" type="range" min="0" max="100" value="50"></label><label>Text color <input class="text-color" type="color" value="#ffffff"></label><label>Background <input class="text-bg" type="color" value="#000000"></label><button class="send-text">Send text</button></details>
      <div class="error" role="alert"></div>
    </div></ha-card>`;
    const q = s => this.shadowRoot.querySelector(s);
    q(".power").onclick = () => this.call(this.state?.state === "on" ? "turn_off" : "turn_on");
    q(".brightness").oninput = e => q(".percent").textContent = e.target.value + "%";
    q(".brightness").onchange = e => this.catalogEffect ? sendCatalog() : this.call("turn_on", {brightness_pct: Number(e.target.value)});
    q(".color").onchange = e => {this.catalogEffect=null;syncDirs();const h=e.target.value; this.call("turn_on",{rgb_color:[1,3,5].map(i=>parseInt(h.slice(i,i+2),16))});};
    const chooseEffect=value=>{
      if(!value)return;
      if(value.startsWith("image:")){
        this.catalogEffect=value.slice(6);direction="fixed";syncDirs();sendCatalog();this.update();
      }else{
        this.catalogEffect=null;syncDirs();this.call("turn_on",{effect:value});this.update();
      }
    };
    q(".effects").onchange=e=>chooseEffect(e.target.value);
    q(".gallery-back").onclick=()=>{this.galleryGroup=null;this.update();};
    this.renderGallery=(images)=>{
      const grid=q(".gallery-grid"), group=this.galleryGroup;
      const icons=["🎅","🎃","🥚","❤️","🦃","☘️","🚩","🎭","🌙","👪","👪","🐾","🔬","🎆","🏪"];
      const items=group?images.filter(v=>v.group===group):images.filter((v,i,a)=>a.findIndex(x=>x.group===v.group)===i);
      const signature=JSON.stringify([group,items.map(v=>v.key),this.catalogEffect,!!this.previews,this.config.preview_animation,this.config.gallery_columns,this.config.gallery_labels]);
      if(grid.dataset.signature===signature)return;
      grid.dataset.signature=signature;
      clearInterval(this.previewTimer);
      grid.style.gridTemplateColumns="repeat("+([2,3,4].includes(Number(this.config.gallery_columns))?Number(this.config.gallery_columns):3)+",minmax(0,1fr))";
      q(".gallery-nav").hidden=!group;
      q(".gallery-title").textContent=items[0]?.category||"";
      grid.replaceChildren(...items.map(v=>{
        const b=document.createElement("button"), symbol=document.createElement("span"), label=document.createElement("span");
        symbol.className="symbol";symbol.textContent=group?(v.frames>1?"▶":"▦"):icons[v.group-1]||"✦";
        label.textContent=group?v.name:v.category;
        const frames=this.previews?.[v.key];
        if(frames?.length){const canvas=document.createElement("canvas");canvas.width=canvas.height=20;canvas.dataset.preview=v.key;canvas.style.cssText="width:100%;max-width:100px;aspect-ratio:1;image-rendering:pixelated";b.append(canvas);}else b.append(symbol);
        if(this.config.gallery_labels!==false)b.append(label);
        b.setAttribute("aria-label",label.textContent);
        b.classList.toggle("on",group&&this.catalogEffect===v.key);
        b.onclick=()=>{if(group){chooseEffect("image:"+v.key);}else{this.galleryGroup=v.group;this.update();}};
        return b;
      }));
      let tick=0;
      const draw=()=>{for(const canvas of grid.querySelectorAll("canvas[data-preview]")){const frames=this.previews[canvas.dataset.preview],frame=frames[tick%frames.length],ctx=canvas.getContext("2d");for(let i=0;i<400;i++){ctx.fillStyle="#"+frame.slice(i*6,i*6+6);ctx.fillRect(i%20,Math.floor(i/20),1,1);}}tick++;};
      draw();if(this.config.preview_animation!==false&&this.isConnected)this.previewTimer=setInterval(draw,400);
    };
    for(const [selector,delta] of [[".prev",-1],[".next",1]])q(selector).onclick=()=>{
      const list=Array.from(q(".effects").options).map(o=>o.value).filter(Boolean);
      if(!list.length)return;
      const i=list.indexOf(q(".effects").value);
      chooseEffect(list[i<0?(delta>0?0:list.length-1):(i+delta+list.length)%list.length]);
    };
    q(".speed").oninput=e=>q(".speed-value").textContent=e.target.value+"%";
    q(".speed").onchange=async e=>{
      if(this.catalogEffect){sendCatalog();return;}
      try{await this._hass.callService("number","set_value",{entity_id:this.config.speed_entity,value:Number(e.target.value)});}catch(err){q(".error").textContent=err?.message||String(err);}
    };
    let direction="fixed", textMode=0, textWeight="normal";
    let pending=Promise.resolve();
    const enqueue=(service,data)=>{
      pending=pending.catch(()=>{}).then(async()=>{
        try{await this._hass.callService("hello_fairy_universal",service,data);q(".error").textContent="";}
        catch(e){q(".error").textContent=e.message||String(e);}
      });
      return pending;
    };
    const dirs=Array.from(this.shadowRoot.querySelectorAll("[data-dir]"));
    const syncDirs=()=>{q(".catalog-directions").hidden=!HF_IMAGE_CATALOG.some(v=>v.key===this.catalogEffect&&v.frames===1);dirs.forEach(b=>b.classList.toggle("on",b.dataset.dir===direction));};
    const sendCatalog=()=>enqueue("select_image",{address:this.config.address||this.state?.attributes.bluetooth_address,group:Number(this.catalogEffect.split(":")[0]),effect:Number(this.catalogEffect.split(":")[1]),direction,speed:Number(q(".speed").value),brightness:Math.max(15,Number(q(".brightness").value))});
    dirs.forEach(b=>b.onclick=()=>{direction=b.dataset.dir;syncDirs();sendCatalog();});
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
      const address=this.config.address||this.state?.attributes.bluetooth_address;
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
    const canvas=q(".drawing canvas");
    const paint=e=>{const rect=canvas.getBoundingClientRect();const x=Math.floor((e.clientX-rect.left)*20/rect.width),y=Math.floor((e.clientY-rect.top)*20/rect.height);if(x>=0&&x<20&&y>=0&&y<20){this.pixels[y*20+x]=this.paint;this.draw();}};
    canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);paint(e);};
    canvas.onpointermove=e=>{if(canvas.hasPointerCapture(e.pointerId))paint(e);};
    this.draw();this.update();
  }
  draw() {
    const ctx=this.shadowRoot.querySelector(".drawing canvas")?.getContext("2d");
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
    q(".meta").textContent=available?[...new Set(meta),"Card 0.1.26"].join(" · "):"Unavailable";
    q(".power").classList.toggle("on",state?.state==="on");
    q(".power").setAttribute("aria-pressed",String(state?.state==="on"));
    const pct=Math.round((a.brightness??255)*100/255);
    if(!this.catalogEffect&&this.shadowRoot.activeElement!==q(".brightness")){q(".brightness").value=pct;q(".percent").textContent=pct+"%";}
    if(Array.isArray(a.rgb_color)&&this.shadowRoot.activeElement!==q(".color"))q(".color").value="#"+a.rgb_color.map(v=>Math.round(v).toString(16).padStart(2,"0")).join("");
    const list=[];
    const select=q(".effects");
    const compatible=a.image_catalog_supported===true || (a.firmware==="4.7.2"&&a.matrix_dimensions==="20×20");
    if(!compatible)this.catalogEffect=null;
    const images=compatible?HF_IMAGE_CATALOG:[];
    const signature=JSON.stringify([list,images]);
    if(select.dataset.signature!==signature){select.replaceChildren(new Option("Select effect",""),...list.map(v=>new Option(v,v)),...Array.from(new Set(images.map(v=>v.category))).map(category=>{const group=document.createElement("optgroup");group.label=category;group.append(...images.filter(v=>v.category===category).map(v=>new Option(v.name,"image:"+v.key)));return group;}));select.dataset.signature=signature;}
    select.value=this.catalogEffect?"image:"+this.catalogEffect:list.includes(a.effect)?a.effect:"";
    const gallery=this.config.effect_view==="gallery"&&images.length>0;
    q(".gallery").hidden=!gallery;
    q(".scenes").hidden=gallery||(!list.length&&!images.length);
    if(gallery)this.renderGallery(images);else{clearInterval(this.previewTimer);q(".gallery-grid").removeAttribute("data-signature");}
    const speed=this._hass.states[this.config.speed_entity];
    q(".speed-row").hidden=(gallery&&!this.galleryGroup)||!this.catalogEffect&&(!speed||!Number.isFinite(Number(speed.state)));
    if(!this.catalogEffect&&speed&&this.shadowRoot.activeElement!==q(".speed")){q(".speed").value=Number(speed.state);q(".speed-value").textContent=speed.state+"%";}
    q(".speed").disabled=!available||q(".speed-row").hidden;
    q(".catalog-directions").hidden=(gallery&&!this.galleryGroup)||!available||!HF_IMAGE_CATALOG.some(v=>v.key===this.catalogEffect&&v.frames===1);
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
    this.form.schema=[{name:"entity",required:true,selector:{entity:{domain:"light"}}},{name:"name",selector:{text:{}}},...["model_entity","firmware_entity","matrix_entity"].map(name=>({name,selector:{entity:{domain:"sensor"}}})),{name:"speed_entity",selector:{entity:{domain:"number"}}},{name:"effect_view",selector:{select:{options:[{value:"list",label:"List"},{value:"gallery",label:"Gallery"}]}}},{name:"gallery_columns",selector:{number:{min:2,max:4,step:1,mode:"box"}}},{name:"gallery_labels",selector:{boolean:{}}},{name:"preview_animation",selector:{boolean:{}}},{name:"matrix_editor",selector:{boolean:{}}},{name:"address",selector:{text:{}}}];
    this.form.data=this.config;
    this.form.computeLabel=s=>({entity:"Light",name:"Card title",model_entity:"Model sensor",firmware_entity:"Firmware sensor",matrix_entity:"Matrix sensor",speed_entity:"Animation speed",effect_view:"Effect selection layout",gallery_columns:"Gallery columns",gallery_labels:"Show effect names",preview_animation:"Animated previews",matrix_editor:"Show 20×20 local editor",address:"Bluetooth address"})[s.name];
  }
}
if(!customElements.get("hello-fairy-card"))customElements.define("hello-fairy-card",HelloFairyCard);
if(!customElements.get("hello-fairy-card-editor"))customElements.define("hello-fairy-card-editor",HelloFairyCardEditor);
window.customCards=window.customCards||[];
if(!window.customCards.some(c=>c.type==="hello-fairy-card"))window.customCards.push({type:"hello-fairy-card",name:"Hello Fairy Universal",description:"Light and curtain controls with local pixel editor",preview:true});
