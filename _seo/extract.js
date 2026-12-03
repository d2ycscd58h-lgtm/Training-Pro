const fs=require('fs');const s=fs.readFileSync(''+require('path').join(__dirname,'..','app.html')+'','utf8');
const a=s.indexOf('const P = (...pts)'), b=s.indexOf('const CAT_KW');
let code=s.slice(a,b);
code=code.replace(/^if \(LANG === 'en'\).*$/m,'');
const pre="var LANG='de';var S={custom:[]};function lsGet(){return null};function lsSet(){};var document={documentElement:{lang:'de'}};var navigator={language:'de'};";
const out=new Function(pre+code+";return {ICONS,BUILTIN,NAME_EN,DESC,DESC_EN,EX_KW};")();
const pa=s.indexOf('const PROGRAMS = ['),pb=s.indexOf('const pgmById');out.PROGRAMS=new Function(s.slice(pa,pb)+';return PROGRAMS;')();
fs.writeFileSync(require('path').join(__dirname,'data.json'),JSON.stringify(out));
console.log(out.BUILTIN.length, Object.keys(out.ICONS).length, Object.keys(out.DESC).length);
