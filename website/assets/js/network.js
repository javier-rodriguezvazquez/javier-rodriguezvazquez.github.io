(function () {
  'use strict';
  const button = document.querySelector('.network-control');
  if (!button) return;
  const network = button.closest('.network-art');
  network.classList.add('is-animated');
  button.hidden = false;
  button.addEventListener('click', function () {
    const paused = network.classList.toggle('is-paused');
    button.textContent = paused ? 'Play' : 'Pause';
    button.setAttribute('aria-label', paused ? 'Play network animation' : 'Pause network animation');
  });
})();
