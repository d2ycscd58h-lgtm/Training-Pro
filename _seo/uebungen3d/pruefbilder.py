import subprocess,time,sys,cv2,numpy as np,base64
from playwright.sync_api import sync_playwright
a,b_,out,port=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]);S=300
s=subprocess.Popen(['python3','-m','http.server',str(port)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,cwd='/home/claude/training-pro');time.sleep(.6)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);c=b.new_context(viewport=dict(width=390,height=844),service_workers='block',locale='de-DE');g=c.new_page();g.on('pageerror',lambda e:print('FEHLER',str(e)[:300]))
        g.goto(f'http://localhost:{port}/app.html');g.wait_for_timeout(1500)
        g.evaluate("""async()=>{window.DREI_TEST=1;const s=document.createElement('script');s.src='drei.js';document.head.append(s);await new Promise(r=>s.onload=r);await Drei3.lade();const st=document.createElement('div');st.style.cssText='position:fixed;left:0;top:0;width:300px;height:300px;z-index:9';document.body.append(st);
        window.tafel=(id)=>{const X=EXA[id],A=Drei3.zeige(st,id,X,EX_MUS[id]),n=X.c.length,o=document.createElement('canvas');o.width=300*n;o.height=300;const g=o.getContext('2d');const gef={};for(let t=0;t<A.plan.D;t+=.05){const i=A.plan.cue(A.plan.at(t));(gef[i]=gef[i]||[]).push(t)}
        for(let i=0;i<n;i++){const l=gef[i]||[0];A.zeichne(l[l.length>>1],0);g.fillStyle='#171a20';g.fillRect(300*i,0,300,300);st.querySelectorAll('canvas').forEach(c=>g.drawImage(c,300*i,0,300,300));g.fillStyle='#fff';g.font='11px sans-serif';g.fillText((i?'':id+': ')+X.c[i][1].slice(0,44),300*i+5,14)}return o.toDataURL('image/jpeg',.88)}}""")
        ids=g.evaluate("()=>[...new Map(Object.keys(EXA).map(i=>[EXA[i],i])).values()]")
        rows=[]
        for i in (ids if a>=0 else 'running treadmill bike crosstrainer stepper rower jumprope'.split())[max(a,0):b_]:
            m=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate('i=>tafel(i)',i).split(',')[1]),np.uint8),1);rows.append(cv2.copyMakeBorder(m[:,:1500],0,0,0,1500-min(1500,m.shape[1]),cv2.BORDER_CONSTANT))
        h=(len(rows)+1)//2;L=rows[:h];R=rows[h:]+[np.zeros_like(rows[0])]*(h-len(rows[h:]));im=np.hstack([np.vstack(L),np.vstack(R)]);cv2.imwrite(out,cv2.resize(im,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA));print(len(ids));b.close()
finally: s.kill()
