<script>
(function(){
  function ready(f){ if(document.readyState!=='loading'){f();} else {document.addEventListener('DOMContentLoaded',f);} }
  ready(function(){
    var q=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s));};

    /* бургер: закрыть после выбора пункта */
    q('.tm .burger').forEach(function(b){
      q('a',b).forEach(function(a){ a.addEventListener('click',function(){ b.open=false; }); });
    });

    /* подсветка текущей страницы в меню */
    var norm=function(x){x=x.replace(/\/+$/,'').replace(/\.html$/,'');if(x==='/index'||x==='')x='/';return x.charAt(0)==='/'?x:'/'+x;};
    var path=norm(location.pathname);
    if(path==='/mentorship'){ path='/individual'; }
    q('.tm .nav a, .tm .burger-panel a').forEach(function(a){
      var h=a.getAttribute('href')||'';
      if(!h||h.charAt(0)==='#'||h.indexOf('#')>-1) return;
      var p=norm(h);
      if(p===path){ a.setAttribute('aria-current','page'); }
    });

    /* наставничество: вкладки (страница /mentorship) */
    var ms=document.getElementById('mentor');
    if(ms){
      var views=q('.m-view',ms), tabs=q('.m-tab',ms);
      var names=['ov','s1','s2','s3'];
      var show=function(v,scroll){
        views.forEach(function(x){ x.hidden = x.getAttribute('data-view')!==v; });
        tabs.forEach(function(t){ t.setAttribute('aria-selected', t.getAttribute('data-m')===v?'true':'false'); });
        try{ history.replaceState(null,'','#'+v); }catch(e){}
        if(scroll){ var t0=q('.m-tabs',ms)[0]; if(t0){ t0.scrollIntoView({behavior:'smooth',block:'start'}); } }
      };
      ms.addEventListener('click',function(e){
        var m=e.target.closest&&e.target.closest('[data-m]');
        if(m){ e.preventDefault(); show(m.getAttribute('data-m'),true); }
      });
      var h0=location.hash.replace('#','');
      show(names.indexOf(h0)>-1?h0:'ov',false);
    }

    /* слайдеры отзывов */
    q('.rev-box').forEach(function(box){
      var rev=q('.rev',box)[0]; if(!rev) return;
      var go=function(d){ var c=q('.card',rev)[0]; var w=c?c.getBoundingClientRect().width+20:400; rev.scrollBy({left:d*w,behavior:'smooth'}); };
      var p=q('.rev-prev',box)[0], n=q('.rev-next',box)[0];
      if(p){ p.addEventListener('click',function(){go(-1);}); }
      if(n){ n.addEventListener('click',function(){go(1);}); }
    });

    /* видео марафона: растянуть 16:9 на фон */
    var rb=q('.rh-bg')[0], rv=q('.rh-video')[0];
    var fit=function(){
      if(!rb||!rv) return;
      var w=rb.clientWidth,h=rb.clientHeight;
      if(w/h>16/9){ rv.style.width=w+'px'; rv.style.height=Math.ceil(w*9/16)+'px'; }
      else { rv.style.height=h+'px'; rv.style.width=Math.ceil(h*16/9)+'px'; }
    };
    fit(); window.addEventListener('resize',fit);
  });

  /* кнопка карточки выбирает нужную услугу в форме записи (попап #popup:booking, поле service) */
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[data-service]'); if(!a) return;
    var ds=a.getAttribute('data-service'), tries=0;
    (function set(){
      var sel=document.querySelector('.t-popup_show select[name="service"]');
      if(sel){
        for(var i=0;i<sel.options.length;i++){
          if(sel.options[i].text.indexOf(ds)===0){ sel.selectedIndex=i; sel.dispatchEvent(new Event('change',{bubbles:true})); break; }
        }
        return;
      }
      if(++tries<25){ setTimeout(set,120); }
    })();
  });
})();
</script>
