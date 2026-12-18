/* 방법 흐름 그림 공통 틀.
   FLOW({title, src, els:{id:{cls, html, w, h, svg}}, scenes:[{cap, dur, set:{...}, then:[[ms,{...}], ...]}]})
   상태 {...}: show:{id:[x,y]} 보이기·옮기기 · hide:[id] · html:{id:'…'} · cls:{id:'a p'} 색 바꾸기
             hl:['spanId'] 노란 칠, pk:['spanId'] 분홍(답) 칠 · w:{id:px} · bar:{id:'70%'}
   장면이 바뀔 때마다 모든 것을 지우고 그 장면의 set을 처음부터 적용한다. 그래서 앞 장면의 물건을
   이어 가려면 set에 다시 적는다(같은 자리면 움직임 없이 그대로 보임). */
function FLOW(cfg){
  document.title=cfg.title;
  const main=document.createElement('main');
  main.innerHTML=`<h1>${cfg.title}</h1><div id="wrap"><div id="stage"></div></div><p id="cap" aria-live="polite"></p>
  <div class="ctl"><button id="prev" aria-label="이전">◀</button><button id="play" aria-label="일시정지">❚❚</button><button id="next" aria-label="다음">▶</button><div class="dots" id="dots"></div></div>
  <p class="src">${cfg.src}</p>`;
  document.body.appendChild(main);
  const $=i=>document.getElementById(i),stage=$('stage');
  if(cfg.height)stage.style.height=cfg.height+'px';
  const H=cfg.height||440;
  const base={};
  for(const id in cfg.els){const d=cfg.els[id];let e;
    if(d.svg){e=document.createElementNS('http://www.w3.org/2000/svg','svg');e.setAttribute('viewBox',`0 0 360 ${H}`);e.style.width='360px';e.style.height=H+'px';e.innerHTML=d.svg;e.setAttribute('class','o')}
    else{e=document.createElement('div');e.className='o '+(d.cls||'');if(d.html!=null)e.innerHTML=d.html;if(d.w)e.style.width=d.w+'px';if(d.h)e.style.height=d.h+'px'}
    e.id=id;stage.appendChild(e);base[id]={cls:e.getAttribute('class'),html:d.html,w:d.w||''};}
  let cur=0,timer=null,subs=[],playing=!matchMedia('(prefers-reduced-motion: reduce)').matches;
  function apply(s){if(!s)return;
    for(const id in (s.html||{}))$(id).innerHTML=s.html[id];
    for(const id in (s.cls||{})){const e=$(id);e.setAttribute('class','o '+s.cls[id])}
    for(const id in (s.w||{}))$(id).style.width=s.w[id]+'px';
    for(const id in (s.show||{})){const e=$(id),[x,y,o]=s.show[id];if(!e.closest('svg')||e.tagName==='svg'){e.style.left=x+'px';e.style.top=y+'px'}e.style.opacity=o==null?1:o}
    (s.hide||[]).forEach(id=>$(id).style.opacity=0);
    (s.hl||[]).forEach(id=>{const e=$(id);e&&e.classList.add('on')});
    (s.pk||[]).forEach(id=>{const e=$(id);e&&e.classList.add('pk')});
    for(const id in (s.bar||{}))$(id).style.width=s.bar[id];}
  function reset(){subs.forEach(clearTimeout);subs=[];
    for(const id in base){const e=$(id);e.style.opacity=0;e.setAttribute('class',base[id].cls);if(base[id].html!=null)e.innerHTML=base[id].html;e.style.width=base[id].w?base[id].w+'px':'';if(e.classList.contains('bar'))e.style.width='0'}
    stage.querySelectorAll('.hl').forEach(h=>h.classList.remove('on','pk'));}
  function scene(n){reset();const sc=cfg.scenes[n];apply(sc.set);(sc.then||[]).forEach(([ms,s])=>subs.push(setTimeout(()=>apply(s),ms)));
    $('cap').textContent=sc.cap;[...$('dots').children].forEach((d,i)=>d.classList.toggle('on',i===n));}
  cfg.scenes.forEach(()=>$('dots').appendChild(document.createElement('i')));
  function go(n){cur=(n+cfg.scenes.length)%cfg.scenes.length;scene(cur);clearTimeout(timer);if(playing)timer=setTimeout(()=>go(cur+1),cfg.scenes[cur].dur||3800)}
  $('prev').onclick=()=>go(cur-1);$('next').onclick=()=>go(cur+1);
  $('play').onclick=()=>{playing=!playing;$('play').textContent=playing?'❚❚':'▶';$('play').setAttribute('aria-label',playing?'일시정지':'재생');go(cur)};
  if(!playing)$('play').textContent='▶';
  function fit(){const w=$('wrap').clientWidth,k=Math.min(w/360,1.4);stage.style.transform=`scale(${k})`;$('wrap').style.height=H*k+'px'}
  addEventListener('resize',fit);fit();go(0);
  window.FLOW_GO=go;
}
