// One Man Army landing: tabs, copy prompt, mobile menu, the approval demo, one entrance on load.
(function () {
  var doc = document.documentElement;
  requestAnimationFrame(function () { requestAnimationFrame(function () { doc.classList.add('is-ready'); }); });

  // Tabs (click and arrow keys; never timed)
  document.querySelectorAll('[role="tablist"]').forEach(function (list) {
    var tabs = Array.prototype.slice.call(list.querySelectorAll('[role="tab"]'));
    function select(tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      var bar = tab.closest('.preview__bar');
      if (bar && bar.scrollWidth > bar.clientWidth) bar.scrollLeft = Math.max(0, tab.offsetLeft - 12);
      if (focus) tab.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t, false); });
      t.addEventListener('keydown', function (e) {
        var n = null;
        if (e.key === 'ArrowRight') n = tabs[(i + 1) % tabs.length];
        else if (e.key === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
        else if (e.key === 'Home') n = tabs[0];
        else if (e.key === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n, true); }
      });
    });
  });

  // Copy the setup prompt
  var toast = document.querySelector('[data-toast]');
  function say(msg) {
    if (!toast) return;
    toast.textContent = msg; toast.hidden = false;
    clearTimeout(toast._h); toast._h = setTimeout(function () { toast.hidden = true; }, 4000);
  }
  document.querySelectorAll('[data-copy-prompt]').forEach(function (b) {
    b.addEventListener('click', function () {
      var text = (function (t) { return (t.content ? t.content.textContent : t.textContent).trim(); })(document.getElementById('setup-prompt'));
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () { say('Setup prompt copied. Paste it into your AI.'); }, function () { say(text); });
      } else { say(text); }
    });
  });

  // Mobile menu
  var btn = document.querySelector('[data-menu]'), drawer = document.getElementById('drawer');
  if (btn && drawer) {
    function setOpen(open) {
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      drawer.classList.toggle('is-open', open);
      drawer.toggleAttribute('inert', !open);
    }
    setOpen(false);
    btn.addEventListener('click', function () { setOpen(btn.getAttribute('aria-expanded') !== 'true'); });
    drawer.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && btn.getAttribute('aria-expanded') === 'true') { setOpen(false); btn.focus(); }
    });
    window.matchMedia('(min-width: 861px)').addEventListener('change', function (m) { if (m.matches) setOpen(false); });
  }

  // The approval demo: nothing leaves until you choose
  var status = document.querySelector('[data-draft-status]');
  document.querySelectorAll('[data-draft]').forEach(function (b) {
    b.addEventListener('click', function () {
      if (!status) return;
      status.textContent = b.getAttribute('data-draft') === 'approve'
        ? 'Approved once. This yes covers this reply only.'
        : 'Stopped. Nothing sent; the draft stays in your outbox.';
    });
  });
})();
