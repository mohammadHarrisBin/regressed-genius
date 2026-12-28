/* Load the episode fonts through the FontFace API. The same faces are also
   declared in CSS; loading them here makes first paint reliable across
   browsers and keeps the exported art identical to the site. */
(function () {
  'use strict';
  if (!('FontFace' in window) || !document.fonts) return;
  var base = window.SECOND_BUILD_FONT_BASE || 'assets/fonts/';
  var faces = [
    ['Bebas Neue', 'BebasNeue-Regular.woff2', '400', 'normal'],
    ['Barlow', 'Barlow-Regular.woff2', '400', 'normal'],
    ['Barlow', 'Barlow-Italic.woff2', '400', 'italic'],
    ['Barlow', 'Barlow-SemiBold.woff2', '600', 'normal'],
    ['Barlow Condensed', 'BarlowCondensed-Medium.woff2', '500', 'normal'],
    ['Barlow Condensed', 'BarlowCondensed-SemiBold.woff2', '600', 'normal'],
    ['Share Tech Mono', 'ShareTechMono-Regular.woff2', '400', 'normal'],
    ['Noto Symbols', 'NotoSans-Symbols.woff2', '100 900', 'normal']
  ];
  faces.forEach(function (face) {
    try {
      var font = new FontFace(face[0], 'url("' + base + face[1] + '")', { weight: face[2], style: face[3] });
      font.load().then(function (loaded) {
        document.fonts.add(loaded);
        document.documentElement.classList.add('fonts-loaded');
      }).catch(function () { /* CSS faces remain as a fallback. */ });
    } catch (e) { /* Ignore old browsers. */ }
  });
})();
