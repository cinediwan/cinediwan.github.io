/* عرض الأرقام بالهندية العربية في النص المعروض فقط. لا يلمس أي داتا أو رابط أو بريد. */
(function(){
  if(window.__arnum)return; window.__arnum=1;
  var AR="٠١٢٣٤٥٦٧٨٩", SEP="٬";
  var SKIP={SCRIPT:1,STYLE:1,TITLE:1,TEXTAREA:1,INPUT:1,SELECT:1,OPTION:1,CODE:1,PRE:1,NOSCRIPT:1};
  function convTok(t){
    if(!/[0-9]/.test(t))return t;
    if(/[@\/\\]/.test(t))return t;
    if(/^\+?[0-9][0-9\-()]{6,}$/.test(t))return t;
    var out=t.replace(/(\d),(?=\d{3}(?!\d))/g,function(_,d){return AR[+d]+SEP;});
    return out.replace(/\d/g,function(d){return AR[+d];});
  }
  function conv(s){return String(s).replace(/\S+/g,convTok);}
  function ok(node){
    var el=node.parentNode;
    while(el&&el.nodeType===1){
      if(SKIP[el.tagName])return false;
      if(el.getAttribute&&el.getAttribute("data-arnum")==="off")return false;
      if(el.isContentEditable)return false;
      el=el.parentElement;
    }
    return true;
  }
  function fix(n){
    if(n&&n.nodeType===3&&n.nodeValue&&/[0-9]/.test(n.nodeValue)&&ok(n)){
      var v=conv(n.nodeValue); if(v!==n.nodeValue)n.nodeValue=v;
    }
  }
  function walk(root){
    var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null), n;
    while((n=w.nextNode())) fix(n);
  }
  function start(){
    walk(document.body);
    new MutationObserver(function(ms){
      for(var i=0;i<ms.length;i++){
        var m=ms[i];
        if(m.type==="characterData"){fix(m.target);continue;}
        for(var j=0;j<m.addedNodes.length;j++){
          var n=m.addedNodes[j];
          if(n.nodeType===3)fix(n);
          else if(n.nodeType===1&&!SKIP[n.tagName])walk(n);
        }
      }
    }).observe(document.body,{childList:true,subtree:true,characterData:true});
  }
  window.arDigits=conv;
  window.arDigitsToLatin=function(s){return String(s==null?"":s).replace(/[٠-٩]/g,function(d){return String(AR.indexOf(d));}).replace(/٬/g,",");};
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",start);
  else start();
})();
