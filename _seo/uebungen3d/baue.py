import base64,gzip,json,sys
k=open('drei_kern.js').read();k=k.replace('/*GERAETE*/',open('geraete.js').read()).replace('function lade(J, buf) {','function lade(J, buf) { Drei._J = J.J;');open('drei.js','w').write(k)
if len(sys.argv)>1:
    z=sys.argv[1];nur=lambda s:s.replace("if (typeof module !== 'undefined') module.exports = Drei;\n",'').replace("if (typeof module !== 'undefined') module.exports = UEB3D;\n",'')
    open(z+'/drei.js','w').write('/* 3D-Übungsfigur der App. Anatomie: BodyParts3D, (c) The Database Center for Life Science, CC BY 4.0, bearbeitet. Quellen: _seo/uebungen3d */\n(() => {\n'+nur(k)+nur(open('posen.js').read())+'const MODELL = '+open('modell.json').read()+';\nconst MODELL_B64 = "'+base64.b64encode(gzip.compress(open('modell.bin','rb').read(),9,mtime=0)).decode()+'";\n'+open('ansicht.js').read()+'})();\n')

