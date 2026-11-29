/* Image viewer: opens an artifact full screen on the same page.
   Close with the X button, the Esc key, or a click outside the image.
   Without JavaScript the link still opens the image file. */
(function () {
  var links = document.querySelectorAll('.artifact .crop a');
  if (!links.length || typeof HTMLDialogElement !== 'function') return;

  var dlg = document.createElement('dialog');
  dlg.className = 'viewer';
  dlg.setAttribute('aria-label', 'Image viewer');
  dlg.innerHTML =
    '<button type="button" class="viewer-close" aria-label="Close image">' +
    '<span aria-hidden="true">&times;</span> Close</button>' +
    '<div class="viewer-stage"><img alt=""></div>' +
    '<p class="viewer-hint">Swipe sideways to see the whole image.</p>';
  document.body.appendChild(dlg);

  var img = dlg.querySelector('img');
  var stage = dlg.querySelector('.viewer-stage');

  function close() { dlg.close(); }
  dlg.querySelector('.viewer-close').addEventListener('click', close);
  // A click on the dark background (not on the image) closes the viewer.
  dlg.addEventListener('click', function (e) {
    if (e.target === dlg || e.target === stage) close();
  });
  dlg.addEventListener('close', function () {
    document.documentElement.classList.remove('viewer-open');
    if (dlg._opener) dlg._opener.focus();
  });

  Array.prototype.forEach.call(links, function (a) {
    a.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return; // let new-tab clicks work
      e.preventDefault();
      var src = a.querySelector('img');
      img.src = a.getAttribute('href');
      img.alt = src ? src.alt : '';
      var w = src && src.naturalWidth, h = src && src.naturalHeight;
      // Very wide images (like the timeline) scroll sideways on phones.
      dlg.classList.toggle('pan', !!(w && h && w / h > 1.8 && window.innerWidth < 700));
      dlg._opener = a;
      document.documentElement.classList.add('viewer-open');
      dlg.showModal();
      stage.scrollLeft = 0;
    });
  });
})();
