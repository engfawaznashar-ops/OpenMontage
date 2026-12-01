const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch(process.env.PW_EXE?{executablePath:process.env.PW_EXE}:{});const p=await b.newPage({viewport:{width:1300,height:2000}});
await p.goto('file://'+process.cwd()+'/thumb.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await (await p.$('#v')).screenshot({path:'cover_ep10_9x16.png'});await b.close();})();
