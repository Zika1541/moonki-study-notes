const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,html,out]=process.argv;fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:560,height:1000},deviceScaleFactor:2});
await p.goto('file://'+html);await p.waitForTimeout(300);
await p.click('#play');// pause
const scenes=await p.evaluate(()=>{const s=document.scripts;return null});
let n=0;const caps=[];
const count=await p.evaluate(()=>document.querySelectorAll('#dots i').length);
for(n=0;n<count;n++){
  await p.evaluate(i=>(window.FLOW_GO||window.go)(i),n);
  // wait for longest 'then' : read from page config not exposed, so wait generously
  await p.waitForTimeout(+(process.argv[4]||3600));
  caps.push(await p.$eval('#cap',e=>e.textContent));
  await (await p.$('#wrap')).screenshot({path:`${out}/s${String(n).padStart(2,'0')}.png`});
}
fs.writeFileSync(out+'/caps.json',JSON.stringify(caps));await b.close();})();
