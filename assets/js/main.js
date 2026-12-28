/* SECOND BUILD — scroll engine for every episode. No dependencies. */
(function () {
  'use strict';

  var exportMode = /(?:\?|&)export=1(?:&|$)/.test(window.location.search);
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches || exportMode;
  if (exportMode) document.body.classList.add('export-mode');
  var progressBar = document.getElementById('progressBar');
  var toTop = document.getElementById('toTop');
  var panels = Array.prototype.slice.call(document.querySelectorAll('.panel'));
  var reveals = Array.prototype.slice.call(document.querySelectorAll('.reveal'));
  var railCurrent = document.getElementById('railCurrent');
  var railTitle = document.getElementById('railTitle');
  var railDrift = document.getElementById('railDrift');
  var endLabel = document.body.getAttribute('data-episode-end') || 'END OF EPISODE 01';
  var endDrift = document.body.getAttribute('data-end-drift') || 'red';
  var totalPanels = panels.length ? (panels.length < 10 ? '0' + panels.length : String(panels.length)) : '12';
  var ticking = false;

  // Reveal panels and bubbles when they enter the viewport.
  if ('IntersectionObserver' in window && !reduceMotion) {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });

    panels.forEach(function (panel) { revealObserver.observe(panel); });
    reveals.forEach(function (el) { revealObserver.observe(el); });
  } else {
    panels.forEach(function (panel) { panel.classList.add('in'); });
    reveals.forEach(function (el) { el.classList.add('in'); });
  }

  function clamp(value, min, max) {
    return Math.min(max, Math.max(min, value));
  }

  function update() {
    ticking = false;
    var doc = document.documentElement;
    var scrollTop = window.pageYOffset || doc.scrollTop || 0;
    var maxScroll = Math.max(1, doc.scrollHeight - window.innerHeight);
    var ratio = clamp(scrollTop / maxScroll, 0, 1);

    if (progressBar) {
      progressBar.style.width = (ratio * 100).toFixed(2) + '%';
    }
    if (toTop) {
      // Only show the back-to-top control near the end card so it never covers a speech bubble.
      toTop.classList.toggle('show', scrollTop > window.innerHeight * 0.9 && scrollTop > maxScroll - window.innerHeight * 1.15);
    }

    var viewportH = window.innerHeight || 800;
    var active = null;
    var closest = Infinity;

    panels.forEach(function (panel) {
      var rect = panel.getBoundingClientRect();
      if (!reduceMotion) {
        var center = rect.top + rect.height / 2;
        var viewCenter = viewportH / 2;
        var span = viewportH / 2 + rect.height / 2;
        var p = clamp((center - viewCenter) / span, -1, 1);
        var shift = p * (rect.height * 0.022);
        panel.style.setProperty('--py', shift.toFixed(1) + 'px');
      }
      if (rect.bottom > 0 && rect.top < viewportH) {
        var dist = Math.abs(rect.top + rect.height / 2 - viewportH * 0.45);
        if (dist < closest) {
          closest = dist;
          active = panel;
        }
      }
    });

    if (active && railCurrent) {
      var idx = active.getAttribute('data-index') || '01';
      railCurrent.textContent = idx.length < 2 ? '0' + idx : idx;
      railTitle.textContent = active.getAttribute('data-title') || '';
      var drift = active.getAttribute('data-drift') || 'amber';
      railDrift.textContent = 'DRIFT · ' + drift.toUpperCase();
      railDrift.className = 'rail-drift ' + drift;
    } else if (railCurrent && scrollTop > maxScroll - viewportH * 0.8) {
      railCurrent.textContent = totalPanels;
      railTitle.textContent = endLabel;
      railDrift.textContent = 'DRIFT · ' + endDrift.toUpperCase();
      railDrift.className = 'rail-drift ' + endDrift;
    }
  }

  function requestUpdate() {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(update);
    }
  }

  window.addEventListener('scroll', requestUpdate, { passive: true });
  window.addEventListener('resize', requestUpdate, { passive: true });
  window.addEventListener('load', requestUpdate);

  if (toTop) {
    toTop.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
    });
  }

  // A small reading-time hint in the episode meta, based on actual panel count.
  var detail = document.querySelector('.ep-detail');
  if (detail && panels.length) {
    detail.textContent = panels.length + ' panels · about 2 minutes';
  }

  update();
})();
