/* Живые картинки студии: <span data-video="путь без расширения"><img неподвижный кадр></span>.
   Сразу виден кадр (и CSS его покачивает), поверх него включается прозрачное видео 24 к/с. Первый кадр видео совпадает с картинкой.
   Видео вместо анимированного WebP: начинает играть, не дожидаясь всего файла, весит вчетверо меньше, декодирует его видеокарта.
   data-pause="7": сыграть до конца, постоять 7 с и повторить; без него — бесконечная петля. */
(function () {
  "use strict";
  var boxes = document.querySelectorAll("[data-video]");
  if (!boxes.length || !("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  // Safari (и все браузеры iPhone) понимает прозрачность только в HEVC, остальные — в WebM
  var ext = /Apple/.test(navigator.vendor) ? ".mov" : ".webm";
  var all = [];

  boxes.forEach(function (box) {
    var v = null, seen = false, timer = 0, rest = +box.getAttribute("data-pause") || 0;
    function play() {
      if (!seen || document.hidden || timer) return;
      if (!v) create();
      if (v.paused) { var p = v.play(); if (p) p.catch(function () {}); }   // запрет автозапуска: повторим при касании
    }
    function create() {
      v = document.createElement("video");
      v.muted = v.defaultMuted = v.playsInline = true;
      v.loop = !rest;
      ["muted", "playsinline", "disableremoteplayback"].forEach(function (a) { v.setAttribute(a, ""); });
      v.setAttribute("aria-hidden", "true");
      v.tabIndex = -1;
      v.preload = "auto";
      v.addEventListener("timeupdate", function on() { if (v.currentTime > 0) { v.removeEventListener("timeupdate", on); box.classList.add("on"); } });
      v.addEventListener("error", function () { box.classList.remove("on"); });
      v.addEventListener("ended", function () {
        timer = setTimeout(function () {
          box.classList.remove("on");                       // мягко к неподвижному кадру, потом с начала
          timer = setTimeout(function () { timer = 0; v.currentTime = 0; box.classList.add("on"); play(); }, 350);
        }, rest * 1000);
      });
      v.src = box.getAttribute("data-video") + ext;
      box.appendChild(v);
    }
    all.push(play);
    new IntersectionObserver(function (e) {
      seen = e[e.length - 1].isIntersecting;
      if (seen) play(); else if (v && !v.ended) v.pause();
    }, { threshold: rest ? .5 : .05 }).observe(box);
  });

  // вкладку вернули на экран, страницу открыли кнопкой «Назад», телефон в режиме энергосбережения дождался касания
  function resume() { all.forEach(function (f) { f(); }); }
  document.addEventListener("visibilitychange", resume);
  addEventListener("pageshow", resume);
  document.addEventListener("touchend", resume, { passive: true });
  document.addEventListener("click", resume);
})();
