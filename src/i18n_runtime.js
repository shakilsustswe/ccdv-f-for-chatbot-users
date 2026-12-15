
/* ---------- Japanese language toggle ---------- */
let LANG=(store.get().lang)||"en";
const L=s=>(LANG==="ja"&&typeof s==="string"&&JA[s])||s;
const JP=[
 [/^Correct\. ([\s\S]*)$/,(m,a)=>"正解。"+L(a)],
 [/^Not quite\. Answer: ([A-D])$/,(m,a)=>"不正解。正解は "+a],
 [/^Not quite\. ([\s\S]*)$/,(m,a)=>"不正解。"+L(a)],
 [/^Correct - ([\s\S]*)$/,(m,a)=>"正解 - "+L(a)],
 [/^No - ([\s\S]*)$/,(m,a)=>"不正解 - "+L(a)],
 [/^([A-D])\. ([\s\S]*)$/,(m,a,b)=>a+". "+L(b)],
 [/^([A-D]) \((right|wrong)\): ([\s\S]*)$/,(m,a,b,c)=>a+(b==="right"?"（正解）: ":"（不正解）: ")+L(c)],
 [/^Select exactly (\d+)\.$/,(m,a)=>a+" つ選んでください。"],
 [/^(\d+)\. ([\s\S]*?)( \(select (\d+)\))?$/,(m,n,q,x,k)=>n+". "+L(q)+(k?"（"+k+" つ選択）":"")],
 [/^Score: (\d+)\/(\d+) \((\d+)%\)\. ([\s\S]*)$/,(m,a,b,c,d)=>"スコア: "+a+"/"+b+"（"+c+"%）。"+L(d)],
 [/^Score: (\d+)\/(\d+) \((\d+)%\)$/,(m,a,b,c)=>"スコア: "+a+"/"+b+"（"+c+"%）"],
 [/^Score: (\d+)\/(\d+)( - [\s\S]*)$/,(m,a,b,c)=>"スコア: "+a+"/"+b+L(c)],
 [/^Question (\d+) of (\d+) - answered (\d+)$/,(m,a,b,c)=>"問題 "+a+" / "+b+"（回答済み "+c+"）"],
 [/^(\d+) of (\d+) correct in (\d+) minutes\. ([\s\S]*)$/,(m,a,b,c,d)=>b+" 問中 "+a+" 問正解（"+c+" 分）。"+L(d)],
 [/^(\d+) exam-style scenario questions for this module[\s\S]*$/,(m,a)=>"このモジュールの試験形式シナリオ問題: "+a+" 問（トラブルシューティング演習から。シナリオ、次にレベル1〜7の順。単一回答、選択肢は毎回シャッフル）。"],
 [/^S(\d+) context: ([\s\S]*)$/,(m,a,b)=>"S"+a+" の状況: "+L(b)],
 [/^(\d+)% \((strong|review)\)$/,(m,a,b)=>a+"%"+(b==="strong"?"（強い）":"（要復習）")],
 [/^- (\d+)% accuracy, (\d+)% of the exam$/,(m,a,b)=>"- 正答率 "+a+"%、試験の "+b+"%"],
 [/^- not practised yet \((\d+)% of the exam\)$/,(m,a)=>"- まだ未練習（試験の "+a+"%）"],
 [/^last: (\d+)%$/,(m,a)=>"前回: "+a+"%"],
 [/^You have (\d+) unanswered question\(s\)\. Submit anyway\?$/,(m,a)=>"未回答が "+a+" 問あります。提出しますか？"],
 [/^(\d)\/6 prompt ingredients$/,(m,a)=>"プロンプトの要素 "+a+"/6"],
 [/^Pass rate: (\d+)\/(\d+)[\s\S]*$/,(m,a,b)=>"合格率: "+a+"/"+b+" ― 同じ出力でも採点方法が違えばスコアも変わる。"],
 [/^L(\d) ([\s\S]+)$/,(m,a,b)=>"L"+a+" "+L(b)]
];
function trText(n){const v=n.nodeValue;if(!v||!v.trim())return;const t=v.trim();let r=JA[t];
 if(!r){for(const [re,f] of JP){const mm=t.match(re);if(mm){r=f(...mm);break;}}}
 if(r&&r!==t)n.nodeValue=v.replace(t,r);}
function trTree(root){if(LANG!=="ja"||!root)return;
 if(root.nodeType===3){if(root.parentElement&&!root.parentElement.closest("pre,code"))trText(root);return;}
 if(root.nodeType!==1||root.closest("pre,code"))return;
 const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentElement&&n.parentElement.closest("pre,code")?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT});
 const list=[];let n;while((n=w.nextNode()))list.push(n);list.forEach(trText);}
new MutationObserver(ms=>{if(LANG!=="ja")return;ms.forEach(m=>{if(m.type==="characterData")trTree(m.target);else m.addedNodes.forEach(trTree);});}).observe(document.body,{subtree:true,childList:true,characterData:true});
const jaConfirm=window.confirm.bind(window);window.confirm=msg=>{if(LANG==="ja"){let r=JA[msg];if(!r)for(const [re,f] of JP){const mm=msg.match(re);if(mm){r=f(...mm);break;}}msg=r||msg;}return jaConfirm(msg);};
function setLang(l){LANG=l;save(st=>{st.lang=l;});document.documentElement.lang=l;render();}
document.documentElement.lang=LANG;
