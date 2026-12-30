{
const PAGE=document.body.dataset.page,$=i=>document.getElementById(i);
const NOTE={2027:'El Fenomeno sale el 1 de enero; la parrilla de F1, el 1 de marzo, con dos pilotos por set.',2026:'Llegan el cine y los clásicos: Volver al futuro, Cars y el BMW E30.',2025:'La primera parrilla completa de Fórmula 1: diez equipos.',2024:'Regresa el F40, ahora en ancho de 8 studs.',2020:'Los autos pasan de 6 a 8 studs de ancho.',2015:'El debut de la línea.'};
const esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`);
const n=new Date,now=`${n.getFullYear()}-${String(n.getMonth()+1).padStart(2,'0')}-${String(n.getDate()).padStart(2,'0')}`;
const M='ene feb mar abr may jun jul ago sep oct nov dic'.split(' '),my=s=>M[s.slice(5,7)-1]+' '+s.slice(0,4),day=s=>`${+s.slice(8)} ${my(s)}`;
const money=v=>'US$'+v.toFixed(2).replace('.',',');
let D=[];
const nowY=n.getFullYear();
/* coleccion: "comprado", "deseado" o null. El estado de venta se calcula con las fechas */
const load=j=>D=j.map(x=>{const out=x.retiro||'',rel=x.lanzamiento||'';
const st=rel&&rel>now?'next':out?(out>=now.slice(0,7)?'on':'off'):x.anio>nowY?'next':rel&&x.anio>=nowY-1?'on':x.promocional?'off':'?';
return{y:x.anio,id:x.numero,name:x.nombre,pc:x.piezas,usd:x.precio_usd,out,rel,st,desc:x.descripcion,type:x.detalles.tipo,themes:x.detalles.tema,brands:x.detalles.marca,photos:x.fotos,render:!!x.render,famous:!!x.famoso,own:x.coleccion=='comprado',want:x.coleccion=='deseado',line:x.linea}});
const LINES={'speed-champions':'Speed Champions',technic:'Technic',disney:'Disney',minecraft:'Minecraft',architecture:'Architecture',icons:'Icons',dc:'DC Super Heroes',brickheadz:'BrickHeadz',duplo:'Duplo',juniors:'Juniors',art:'Art','brick-sketches':'Brick Sketches','lego-movie':'The LEGO Movie',dimensions:'Dimensions',games:'Juegos','super-hero-girls':'DC Super Hero Girls'};
/* pestañas: todos, una línea, una categoría (data-cat) o una colección por línea */
const CATEGORY=document.body.dataset.cat,MIXED=PAGE=='todos'||!!CATEGORY;
const NA='Sin información';
/* detalles de cada set: tipo (uno solo), tema y marca. Este es el orden de los tipos dentro de cada año y en las listas */
const TIPOS=['Fórmula 1','Carreras','Superdeportivo','Deportivo','Clásico','Batimóvil','Todoterreno','Camión','Construcción','Agricultura','Moto','Aire','Agua','Espacio','Tren','Robots','Castillos','Casas y edificios','Aventuras','Personajes','Criaturas','Decoración','Cajas y calendarios','Universales y piezas'];
const rank=s=>(TIPOS.indexOf(s.type)+1)||TIPOS.length+1,byType=(a,b)=>rank(a)-rank(b);
const statusText=s=>s.st=='?'?['na',`Estado: ${NA.toLowerCase()}`]:s.st=='next'?['next',s.rel?`Sale el ${day(s.rel)}`:`Sale en ${s.y}`]:s.st=='off'?['',`Descontinuado${s.out?' '+my(s.out):''}`]:s.out==now.slice(0,7)?['last','Último mes a la venta']:['on',`A la venta${s.out?', hasta '+my(s.out):''}`];
const status=s=>{const[c,t]=statusText(s);return`<b class="status ${c}">${t}</b>`};

/* menú y pie */
const NAV=[['todos','Todos'],['Línea',[['speed-champions','Speed Champions'],['technic','Technic'],['disney','Disney'],['minecraft','Minecraft'],['architecture','Architecture'],['icons','Icons']]],['Categoría',[['batman','Batman']]],['Listas',[['inventario','Comprados'],['deseados','Deseados'],['famosos','Famosos']]]];
const link=([key,text])=>`<a href="${key}.html"${PAGE==key?' aria-current="page"':''}>${text}</a>`;
const here=NAV.flatMap(([a,b])=>Array.isArray(b)?b:[[a,b]]).find(([k])=>k==PAGE)?.[1]||'';
document.body.insertAdjacentHTML('afterbegin',`<nav id="menu" aria-label="Menú"><div class="in"><a class="home" href="index.html"><img src="img/favicon.png?v=2" width="40" height="40" alt="Inicio"><span class="brand">Catálogo de sets</span></a><span class="here">${here}</span><button id="mtoggle" aria-expanded="false" aria-controls="mlist" aria-label="Abrir menú"><svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><path d="M3 6h16M3 11h16M3 16h16" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg></button>
<div id="mlist" hidden>${NAV.map(([a,b])=>Array.isArray(b)?`<p>${a}</p><div class="group" role="group" aria-label="${a}">${b.map(link).join('')}</div>`:link([a,b])).join('')}</div></div></nav>`);
const menu=open=>{$('mlist').hidden=!open;$('mtoggle').setAttribute('aria-expanded',!!open);$('mtoggle').setAttribute('aria-label',open?'Cerrar menú':'Abrir menú')};
$('mtoggle').onclick=()=>menu($('mlist').hidden);
document.addEventListener('click',e=>{if(!$('menu').contains(e.target))menu()});
document.addEventListener('keydown',e=>{if(e.key=='Escape'&&!$('mlist').hidden){menu();$('mtoggle').focus()}});
document.body.insertAdjacentHTML('beforeend',`<footer><div class="in">
<p>Datos revisados el 29 de diciembre de 2026. Precio de lanzamiento en Estados Unidos; en Colombia varía. Las fechas de retiro son las previstas por sitios especializados, no por LEGO.</p>
<p>Las fotos de producto y de minifiguras son © del Grupo LEGO, vía Rebrickable y LEGO.com. Las imágenes marcadas «Render» son modelos 3D propios que evocan el auto; no son copias del set. Los enlaces de compra no nos dan comisión. Los sets fuera de Speed Champions vienen de Rebrickable; los precios y fechas de Technic, Disney, Minecraft, Architecture e Icons, de BrickRanker.</p>
<p>Fuentes: <a href="https://en.wikipedia.org/wiki/Lego_Speed_Champions">Wikipedia</a>, <a href="https://www.brickinvesting.com/lego-theme/speed-champions/all">BrickInvesting</a>, <a href="https://www.brickfanatics.com/us/lego-speed-champions">Brick Fanatics</a> <a href="https://brickonomics.net/sets/retiring/speed-champions">Brickonomics</a> y <a href="https://brickranker.com">BrickRanker</a>.</p>
<p>Página de aficionados, sin relación con el Grupo LEGO. LEGO, Speed Champions y Technic son marcas del Grupo LEGO.</p></div></footer>`);

/* imágenes: foto, caja, minifiguras y render (que también es el respaldo) */
const images=s=>{const L=s.photos.map(e=>({src:e.url,tag:'© LEGO',cap:`${e.texto}. ${e.credito}`}));
if(s.render)L.push({src:`img/${s.id}.webp`,tag:'Render',cap:'Render 3D propio; no es una copia del set.',own:true});
if(!L.length)L.push({src:'img/sin-foto.svg',tag:'',cap:'Sin foto disponible.',own:true});return L};
const slide=(s,i,el,attr)=>`<${el} ${attr}><img src="${esc(i.src)}" alt="${esc(s.name)}" data-cap="${esc(i.cap)}" width="512" height="400" loading="lazy" decoding="async" draggable="false" ${i.own?'data-own':''}>${i.tag?`<span class="tag">${i.tag}</span>`:''}</${el}>`;
const at=t=>Math.round(t.scrollLeft/(t.clientWidth||1));
const go=(t,k,smooth)=>t.scrollTo({left:k*t.clientWidth,behavior:smooth?'smooth':'instant'});
const sync=car=>{const t=car.querySelector('.slides'),d=car.querySelector('.dots'),i=at(t);if(d){while(d.children.length>t.children.length)d.lastChild.remove();[...d.children].forEach((x,k)=>x.classList.toggle('on',k==i));d.hidden=t.children.length<2}
const sheet=car.closest('.sheet');if(sheet){const imgs=[...t.querySelectorAll('img')];sheet.querySelector('.caption').textContent=imgs[i]?.dataset.cap||'';sheet.querySelectorAll('.thumbs button').forEach((b,k)=>b.setAttribute('aria-current',k==i))}};
document.addEventListener('scroll',e=>{if(e.target.classList?.contains('slides'))sync(e.target.parentNode)},true);
document.addEventListener('error',e=>{const i=e.target,car=i.closest?.('.car');if(!car||i.dataset.own!==undefined)return;
const box=i.parentNode;if(box.parentNode.children.length==1){i.dataset.own='';i.src='img/sin-foto.svg';box.querySelector('.tag')?.remove();return}const k=[...box.parentNode.children].indexOf(box);box.remove();car.closest('.sheet')?.querySelectorAll('.thumbs button')[k]?.remove();sync(car)},true);
/* con mouse, pasar por encima de la tarjeta cambia de foto */
document.addEventListener('pointermove',e=>{const t=e.pointerType=='mouse'&&e.target.closest?.('.set .slides');if(!t)return;const r=t.getBoundingClientRect(),k=Math.min(t.children.length-1,Math.max(0,Math.floor((e.clientX-r.left)/r.width*t.children.length)));if(at(t)!=k)go(t,k)});
document.addEventListener('pointerout',e=>{const t=e.pointerType=='mouse'&&e.target.closest?.('.set .slides');if(t&&!t.contains(e.relatedTarget))go(t,0)});

/* famoso y además comprado o deseado: marco doble, con el dorado o azul por fuera */
const mark=s=>(s.own?' owned':s.want?' wished':'')+(s.famous?' famous':'');
const badge=s=>(s.own?'<em class="mine">✓ Lo tengo</em>':s.want?'<em class="wanted">♡ Lo quiero</em>':'')+(s.famous?' <em class="star">★ Famoso</em>':'');
/* etiquetas de colores: el color depende del texto y cada una lleva a su vista */
const PALETTE=['#c8102e','#1668dc','#0b7a3b','#7b2fbe','#b04308','#00707a','#c2186a','#ffd21f','#4453a6','#8a5a00'];
const COLORS={Ferrari:'#c8102e',McLaren:'#ff8a00',Lamborghini:'#ffd21f',BMW:'#1668dc',Mercedes:'#00707a','Fórmula 1':'#c8102e',Batman:'#1b1717',Frozen:'#1668dc',Princesas:'#c2186a',Castillos:'#7b2fbe',Deportivo:'#0b7a3b',Superdeportivo:'#b04308','Clásico':'#4453a6','Cine y TV':'#00707a'};
const color=t=>{const c=COLORS[t]||PALETTE[[...t].reduce((a,x)=>a*31+x.charCodeAt(0)>>>0,7)%PALETTE.length];return`background:${c};border-color:${c==='#1b1717'?'#ffd21f':c};color:${['#ffd21f','#ff8a00'].includes(c)?'#1b1717':'#fff'}`};
const chip=(text,href)=>`<a href="${href}" style="${color(String(text))}">${esc(String(text))}</a>`;
const tagLink=t=>chip(t,`todos.html?d=${encodeURIComponent(t)}`);
const lineLink=k=>chip(LINES[k],NAV[1][1].some(([p])=>p==k)?`${k}.html`:`todos.html?l=${k}`);
/* bajo la imagen, en una línea: línea o año (según la pestaña), tipo, tema y marca */
const chips=s=>{const first=MIXED?lineLink(s.line):['inventario','deseados','famosos'].includes(PAGE)?chip(s.y,`todos.html#y${s.y}`):'';return`<p class="chips">${first}${[s.type,...s.themes.filter(t=>t!=CATEGORY),...s.brands].filter(Boolean).map(tagLink).join('')}</p>`};
/* sobre la imagen: íconos de comprado, deseado y famoso */
const ICON={mine:['Lo tengo','<path d="M6 8h12l1.2 12H4.8zM9 10V7a3 3 0 0 1 6 0v3" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>'],wanted:['Lo quiero','<path d="M12 20S4 15 4 9.5A4 4 0 0 1 12 7a4 4 0 0 1 8 2.500C20 15 12 20 12 20z" fill="currentColor"/>'],star:['Famoso','<path d="m12 3 2.7 5.6 6.1.8-4.5 4.3 1.1 6.1L12 16.900l-5.4 2.900 1.1-6.100L3.2 9.400l6.1-.800z" fill="currentColor"/>']};
const flags=s=>{const L=[s.own?'mine':s.want?'wanted':'',s.famous?'star':''].filter(Boolean);return L.length?`<span class="flags">${L.map(k=>`<span class="flag ${k}" role="img" aria-label="${ICON[k][0]}" title="${ICON[k][0]}"><svg viewBox="0 0 24 24" aria-hidden="true">${ICON[k][1]}</svg></span>`).join('')}</span>`:''};
const card=s=>{const L=images(s),href=`#set-${s.id}`;return`<article class="set${mark(s)}"><div class="car"><div class="slides">${L.map(i=>slide(s,i,'a',`href="${href}" tabindex="-1"`)).join('')}</div>${flags(s)}<div class="dots" aria-hidden="true"${L.length<2?' hidden':''}>${L.map((_,k)=>`<i class="${k?'':'on'}"></i>`).join('')}</div></div><a href="${href}"><h3>${esc(s.name)}</h3></a>${chips(s)}<span>${s.id} · ${s.pc?s.pc+' piezas':'piezas: sin información'} · ${s.usd!=null?money(s.usd):'precio: sin información'}</span>${status(s)}</article>`};

/* ficha grande */
const shops=s=>{const old=s.st=='off'||s.id<'4'||s.st=='?'&&s.y<nowY-1;return[['lego-us','LEGO Estados Unidos',old?`https://www.lego.com/en-us/search?q=${s.id}`:`https://www.lego.com/en-us/product/${s.id}`],['lego-co','LEGO Colombia',`https://tiendalego.com.co/search?q=${s.id}`],['amazon','Amazon',`https://www.amazon.com/s?k=LEGO+${s.id}`],['mercadolibre','Mercado Libre Colombia',`https://listado.mercadolibre.com.co/lego-${s.id}`]]};
/* fichas del set en otros sitios */
const refs=s=>[['LEGO',shops(s)[0][2]],['Brickset',`https://brickset.com/sets/${s.id}-1`],['BrickLink',`https://www.bricklink.com/v2/catalog/catalogitem.page?S=${s.id}-1`]];
const na=`<span class="na">${NA}</span>`;
const sheet=s=>{const L=images(s),facts=[['Número',s.id],['Línea',LINES[s.line]],['Año',s.y],['Piezas',s.pc],['Precio de lanzamiento',s.usd!=null&&money(s.usd)],['Precio por pieza',s.usd!=null&&s.pc&&money(s.usd/s.pc)],['Estado',s.st!='?'&&statusText(s)[1]],['Lanzamiento',s.rel&&day(s.rel)],['Retiro previsto',s.out&&my(s.out)],['Mi colección',s.own?'Comprado':s.want?'Deseado':'Ninguno'],
['Detalles',`<span class="tags">${[s.type,...s.themes,...s.brands].filter(Boolean).map(tagLink).join('')}</span>`]];
return`<button class="close" aria-label="Cerrar">✕</button><div class="sheet${mark(s)}"><div><div class="car"><div class="slides" tabindex="0">${L.map(i=>slide(s,i,'figure','')).join('')}</div></div><p class="caption">${esc(L[0].cap)}</p><div class="thumbs">${L.map((i,k)=>`<button data-k="${k}" aria-label="Imagen ${k+1}" aria-current="${!k}"><img src="${esc(i.src)}" alt="" loading="lazy"></button>`).join('')}</div></div>
<div><h2 id="stitle">${esc(s.name)}</h2>${status(s)} ${badge(s)}<h3>Descripción</h3><p>${s.desc?esc(s.desc):na}</p><dl>${facts.map(([a,b])=>`<dt>${a}</dt><dd>${b||na}</dd>`).join('')}</dl><h3>Más información</h3><div class="refs">${refs(s).map(([n,u])=>`<a href="${u}" target="_blank" rel="noopener">${n} ↗</a>`).join('')}</div><h3>Comprar</h3><div class="buy">${shops(s).map(([i,n,u])=>`<a href="${u}" target="_blank" rel="noopener" aria-label="Comprar en ${n}" title="${n}"><img src="img/tiendas/${i}.png" alt="" width="64" height="64"></a>`).join('')}</div></div></div>`};
document.body.insertAdjacentHTML('beforeend','<dialog aria-labelledby="stitle"></dialog>');
const dlg=document.querySelector('dialog');let pushed=false;
const route=()=>{const s=D.find(x=>location.hash==`#set-${x.id}`);if(s){dlg.innerHTML=sheet(s);if(!dlg.open)dlg.showModal();dlg.scrollTop=0}else if(dlg.open){pushed=false;dlg.close()}};
addEventListener('hashchange',()=>{pushed=location.hash.startsWith('#set-');route()});
dlg.addEventListener('close',()=>{if(!location.hash.startsWith('#set-'))return;if(pushed){pushed=false;history.back()}else history.replaceState(null,'',location.pathname+location.search)});
dlg.addEventListener('click',e=>{if(e.target==dlg||e.target.closest('.close'))return dlg.close();const b=e.target.closest('[data-k]');if(b){const t=dlg.querySelector('.slides');go(t,[...b.parentNode.children].indexOf(b),true)}});
dlg.addEventListener('keydown',e=>{const d={ArrowLeft:-1,ArrowRight:1}[e.key];if(!d)return;e.preventDefault();const t=dlg.querySelector('.slides');go(t,at(t)+d,true)});

/* portada con varias imágenes: avanza sola; se puede deslizar o tocar los puntos */
const shots=document.querySelector('.shots');
if(shots?.querySelector('.dots')){const t=shots.querySelector('.slides');let held=false;
shots.querySelectorAll('.dots button').forEach((b,k)=>b.onclick=()=>go(t,k,true));
for(const[ev,v]of[['pointerenter',true],['pointerleave',false],['touchstart',true],['touchend',false]])shots.addEventListener(ev,()=>held=v,{passive:true});
if(!matchMedia('(prefers-reduced-motion:reduce)').matches)setInterval(()=>{if(!held&&!document.hidden&&!dlg.open)go(t,(at(t)+1)%t.children.length,true)},6000)}

/* inicio */
const mini=s=>`<a class="mini set${mark(s)}" href="#set-${s.id}"><div class="car"><div class="slides">${slide(s,images(s)[0],'span','')}</div>${flags(s)}</div><h3>${esc(s.name)}</h3><span>${LINES[s.line]} · ${s.y}</span></a>`;
const shelf=(title,list,href)=>list.length?`<section><div class="shelf"><h2 class="title">${title}</h2>${href?`<a href="${href}">Ver los ${list.length} →</a>`:''}</div><div class="minis">${list.slice(0,4).map(mini).join('')}</div></section>`:'';
const home=()=>{const newest=flag=>D.filter(s=>s[flag]).sort((a,b)=>b.y-a.y||(b.rel||'').localeCompare(a.rel||''));
const next=D.filter(s=>s.st=='next'&&s.rel).sort((a,b)=>a.rel.localeCompare(b.rel)),last=D.filter(s=>s.st=='on'&&s.out).sort((a,b)=>a.out.localeCompare(b.out));
const line=([k,c,text])=>{const A=D.filter(s=>s.line==k);return`<a class="cover-${c}" href="${k}.html"><h2>${LINES[k]} →</h2><span>${A.length} ${text}, desde ${Math.min(...A.map(s=>s.y))}</span></a>`};
$('home').innerHTML=`<div class="lines">${[['speed-champions','speed','sets de carros'],['technic','technic','sets'],['disney','disney','sets'],['minecraft','mc','sets'],['architecture','architecture','sets'],['icons','icons','sets']].map(line).join('')}</div>
${shelf('★ Famosos',newest('famous'),'famosos.html')}${shelf('♡ Deseados',newest('want'),'deseados.html')}${shelf('✓ Comprados',newest('own'),'inventario.html')}
<div class="stats">${[[D.length,'sets en el catálogo'],[D.filter(s=>s.st=='on').length,'a la venta'],[next.length,'con fecha de salida'],[new Set(D.map(s=>s.y)).size,'años de historia']].map(([a,b])=>`<div class="tile"><b>${a}</b>${b}</div>`).join('')}</div>
${shelf('Lo que viene',next)}${shelf('Se van pronto',last)}`};

/* inventario: lo comprado, por línea */
const collection=(flag,empty)=>{$('inv').innerHTML=Object.entries(LINES).map(([k,name])=>{const g=D.filter(s=>s[flag]&&s.line==k).sort(byType),pc=g.reduce((a,s)=>a+(s.pc||0),0);
return g.length?`<section><div class="yh"><h2>${name}</h2><p>${g.length} ${g.length==1?'set':'sets'} · ${pc} piezas</p></div><div class="grid">${g.map(card).join('')}</div></section>`:''}).join('')||`<p id="none">${empty}.</p>`};

/* catálogo */
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const ST={on:'A la venta',next:'Próximos',off:'Descontinuados','?':'Sin información'};
let S={q:'',tipo:'',tema:'',marca:'',line:'',st:'all',asc:false,own:false,want:false,famous:false};
const inPage=s=>PAGE=='todos'||(CATEGORY?s.themes.includes(CATEGORY):s.line==PAGE);
/* filtros de detalles, en este orden */
const GROUPS=['tipo','tema','marca'],values=(s,g)=>g=='tipo'?[s.type]:g=='tema'?s.themes:s.brands;
const options=(A,g)=>{const c={};A.forEach(s=>values(s,g).forEach(v=>c[v]=(c[v]||0)+1));if(S[g])c[S[g]]??=0;if(CATEGORY)delete c[CATEGORY];
return Object.entries(c).sort(([a],[b])=>g=='tipo'?TIPOS.indexOf(a)-TIPOS.indexOf(b):a.localeCompare(b))};
const draw=()=>{const A=D.filter(s=>inPage(s)&&(!S.line||s.line==S.line)),q=norm(S.q).split(/\s+/).filter(Boolean);
$('state').innerHTML=Object.entries(ST).map(([k,v])=>[k,v,A.filter(s=>s.st==k).length]).filter(([k,,n])=>n||k==S.st).map(([k,v,n])=>`<button data-s="${k}" aria-pressed="${k==S.st}">${v} ${n}</button>`).join('');
const L=A.filter(s=>(!S.own||s.own)&&(!S.want||s.want)&&(!S.famous||s.famous)&&(S.st=='all'||s.st==S.st)&&GROUPS.every(g=>!S[g]||values(s,g).includes(S[g]))&&q.every(w=>norm([s.name,s.id,s.y,s.type,...s.themes,...s.brands].join(' ')).includes(w)));
GROUPS.forEach(g=>{const o=options(A,g);$('f-'+g).innerHTML=o.map(([v,n])=>`<button data-u="${esc(v)}" aria-pressed="${v==S[g]}">${esc(v)} ${n}</button>`).join('');$('f-'+g).closest('details').hidden=!o.length});
/* cada grupo cerrado muestra lo que tiene elegido */
[S.st=='all'?'':ST[S.st],[S.own&&'Comprados',S.want&&'Deseados',S.famous&&'Famosos'].filter(Boolean).join(', '),...GROUPS.map(g=>S[g])].forEach((t,k)=>document.querySelectorAll('#panel summary b')[k].textContent=t);
const Y=[...new Set(L.map(s=>s.y))].sort((a,b)=>S.asc?a-b:b-a);
const active=(S.st!='all')+GROUPS.filter(g=>S[g]).length+!!S.line+S.famous+S.own+S.want+!!q.length;$('fnum').textContent=active;$('fnum').hidden=!active;$('ftoggle').classList.toggle('on',!!active);$('clear').disabled=!active;
for(const[k,id,name]of[['own','own','Comprados'],['want','wish','Deseados'],['famous','fame','Famosos']]){$(id).textContent=`${name} ${A.filter(s=>s[k]).length}`;$(id).setAttribute('aria-pressed',S[k])}
$('order').textContent=S.asc?'↑ Antiguos':'↓ Nuevos';$('order').title=S.asc?'Más antiguos primero':'Más nuevos primero';$('order').setAttribute('aria-label',$('order').title);
$('count').textContent=L.length==1?'1 set':L.length+' sets';
$('years').innerHTML=Y.map(y=>`<a href="#y${y}">${y}</a>`).join('');
$('list').innerHTML=Y.map(y=>{const g=L.filter(s=>s.y==y).sort(byType);return`<section id="y${y}"><div class="yh"><h2>${y}</h2><p>${g.length} ${g.length==1?'set':'sets'}. ${PAGE=='speed-champions'&&NOTE[y]||''}</p></div><div class="grid">${g.map(card).join('')}</div></section>`}).join('')||'<p id="none">Ningún set coincide. Prueba con otra categoría o limpia los filtros.</p>'};
const catalog=()=>{
const d=new URLSearchParams(location.search).get('d'),g=GROUPS.find(g=>D.some(s=>inPage(s)&&values(s,g).includes(d)));if(g)S[g]=d;
const l=new URLSearchParams(location.search).get('l');if($('line')&&LINES[l])S.line=l;
if($('line')){$('line').innerHTML='<option value="">Línea: todas</option>'+Object.entries(LINES).filter(([k])=>D.some(s=>inPage(s)&&s.line==k)).map(([k,v])=>`<option value="${k}">${v}</option>`).join('');$('line').value=S.line}
if($('line'))$('line').onchange=e=>{S.line=e.target.value;redraw()};
const panel=open=>{$('panel').hidden=!open;$('ftoggle').setAttribute('aria-expanded',!!open)};
$('ftoggle').onclick=()=>panel($('panel').hidden);
document.addEventListener('click',e=>{if(e.target.isConnected&&!$('bar').contains(e.target))panel()});
document.addEventListener('keydown',e=>{if(e.key=='Escape'&&!dlg.open)panel()});
/* al filtrar desde abajo, volver al inicio de la lista */
const redraw=()=>{draw();const top=$('list').offsetTop-$('bar').offsetHeight;if(scrollY>top)scrollTo({top,behavior:'instant'})};
$('q').oninput=e=>{S.q=e.target.value;redraw()};
$('state').onclick=e=>{const b=e.target.closest('button');if(b){S.st=S.st==b.dataset.s?'all':b.dataset.s;redraw()}};
GROUPS.forEach(g=>$('f-'+g).onclick=e=>{const b=e.target.closest('button');if(b){S[g]=S[g]==b.dataset.u?'':b.dataset.u;redraw()}});
$('own').onclick=()=>{S.own=!S.own;redraw()};
$('wish').onclick=()=>{S.want=!S.want;redraw()};
$('fame').onclick=()=>{S.famous=!S.famous;redraw()};
$('clear').onclick=()=>{S.st='all';S.own=S.want=S.famous=false;S.q=$('q').value='';S.tipo=S.tema=S.marca='';S.line='';if($('line'))$('line').value='';redraw()};
$('order').onclick=()=>{S.asc=!S.asc;redraw()};
draw()};

fetch('data/sets.json').then(r=>{if(!r.ok)throw Error(r.status);return r.json()}).then(j=>{load(j);PAGE=='home'?home():PAGE=='inventario'?collection('own','Todavía no tienes sets'):PAGE=='deseados'?collection('want','Todavía no hay deseados'):PAGE=='famosos'?collection('famous','Todavía no hay sets famosos'):catalog();
route();if(/^#y\d/.test(location.hash))document.getElementById(location.hash.slice(1))?.scrollIntoView()}).catch(e=>{console.error(e);($('list')||$('home')||$('inv')).innerHTML='<p id="none">No se pudieron cargar los sets. Recarga la página.</p>'});
}
