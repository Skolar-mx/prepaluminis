(function(){
  var WA='527291052818';
  // Menú móvil
  var btn=document.getElementById('btn-menu'),menu=document.getElementById('menu');
  if(btn){btn.addEventListener('click',function(){menu.classList.toggle('abierto');btn.innerHTML=menu.classList.contains('abierto')?'<i class="fas fa-times"></i>':'<i class="fas fa-bars"></i>';});}
  // Sombra del header y botón subir
  var header=document.getElementById('header'),subir=document.getElementById('subir');
  function alScroll(){var y=window.scrollY;header&&header.classList.toggle('con-sombra',y>60);subir&&subir.classList.toggle('visible',y>500);}
  window.addEventListener('scroll',alScroll,{passive:true});alScroll();
  subir&&subir.addEventListener('click',function(e){e.preventDefault();window.scrollTo({top:0,behavior:'smooth'});});
  var anio=document.getElementById('anio');if(anio)anio.textContent=new Date().getFullYear();

  // Contadores, barras y apariciones
  function contar(el){var fin=+el.dataset.fin,t0=null,dur=1800;function paso(t){if(!t0)t0=t;var p=Math.min((t-t0)/dur,1);el.textContent=Math.round(fin*(1-Math.pow(1-p,3))).toLocaleString('es-MX');if(p<1)requestAnimationFrame(paso);}requestAnimationFrame(paso);}
  var obs='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var el=e.target;
    if(el.classList.contains('contar'))contar(el);else if(el.classList.contains('relleno'))el.style.width=el.dataset.pct+'%';else el.classList.add('visto');obs.unobserve(el);});},{threshold:.15}):null;
  document.querySelectorAll('.contar,.relleno,.aparece').forEach(function(el){if(obs)obs.observe(el);else{if(el.classList.contains('contar'))el.textContent=(+el.dataset.fin).toLocaleString('es-MX');else if(el.classList.contains('relleno'))el.style.width=el.dataset.pct+'%';else el.classList.add('visto');}});

  // Lightbox (galería y video)
  var lb=document.getElementById('lightbox');if(!lb)return;
  var caja=lb.querySelector('.lb-contenido'),fotos=[].slice.call(document.querySelectorAll('.foto-gal')),idx=0;
  function abrir(html,gal){caja.innerHTML=html;lb.classList.add('abierto');lb.querySelectorAll('.nav').forEach(function(b){b.style.display=gal?'':'none';});document.body.style.overflow='hidden';}
  function cerrar(){lb.classList.remove('abierto');caja.innerHTML='';document.body.style.overflow='';}
  function foto(i){idx=(i+fotos.length)%fotos.length;abrir('<img src="'+fotos[idx].getAttribute('href')+'" alt="">',true);}
  fotos.forEach(function(a,i){a.addEventListener('click',function(e){e.preventDefault();foto(i);});});
  document.querySelectorAll('[data-video]').forEach(function(b){b.addEventListener('click',function(){abrir('<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/'+b.dataset.video+'?autoplay=1" allow="autoplay; encrypted-media; fullscreen" allowfullscreen title="Video"></iframe></div>',false);});});
  lb.querySelector('.cerrar').addEventListener('click',cerrar);
  lb.querySelector('.prev').addEventListener('click',function(){foto(idx-1);});
  lb.querySelector('.next').addEventListener('click',function(){foto(idx+1);});
  lb.addEventListener('click',function(e){if(e.target===lb)cerrar();});
  document.addEventListener('keydown',function(e){if(!lb.classList.contains('abierto'))return;if(e.key==='Escape')cerrar();if(fotos.length&&caja.querySelector('img')){if(e.key==='ArrowLeft')foto(idx-1);if(e.key==='ArrowRight')foto(idx+1);}});

  // Formulario de contacto → WhatsApp
  var f=document.getElementById('form-contacto');
  if(f){f.addEventListener('submit',function(e){e.preventDefault();var d=new FormData(f),falta=[];
    ['nombre','correo','telefono'].forEach(function(k){var c=f.elements[k];var ok=c.value.trim()&&c.checkValidity();c.style.borderColor=ok?'':'#ff6b6b';if(!ok)falta.push(k);});
    if(falta.length)return;
    var txt='Hola, me gustaría recibir informes de Prepa Luminis.\n\nNombre: '+d.get('nombre')+'\nCorreo: '+d.get('correo')+'\nTeléfono: '+d.get('telefono')+(d.get('mensaje')?'\nMensaje: '+d.get('mensaje'):'');
    window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(txt),'_blank');});}
})();
