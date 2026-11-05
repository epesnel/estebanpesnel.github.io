---
layout: archive
title: ""
permalink: /resume/
author_profile: false
redirect_from:
  - /cv
  - /cv/
---

{% include base_path %}

<style>
.cv-tags { margin-top: 0.6em; }
.cv-tag { display: inline-block; background: var(--accent-subtle); border-radius: 20px; padding: 0.15em 0.65em; font-size: 0.74em; margin: 2px 4px 2px 0; color: var(--accent); }

/* ══ Horizontal timeline — vertical scroll moves it forward ══ */
.hl-hint { position: absolute; left: 24px; bottom: 1.2em; font-size: 0.8em; color: var(--text-muted); transition: opacity 0.3s ease; }
.hl.started .hl-hint { opacity: 0; }
.breadcrumbs { display: none !important; }
.strip-content { padding-bottom: 0 !important; }
.archive { margin-bottom: 0 !important; }
.hl { position: relative; margin: 0; }
.hl-stage { position: relative; overflow-x: auto; height: 560px; }
.js-hl .hl-stage {
  overflow: hidden; position: sticky; top: 70px;   /* top + height are set by the script */
  height: calc(100vh - 70px);
  display: flex; align-items: center;
}
/* One row: all the text sits above the line (card, then its date), the line and its dots
   below. The group is centred in the stage, so there is generous, equal space above and below. */
.hl-track {
  position: relative; display: flex; align-items: flex-end;
  width: max-content; padding: 0 24px; will-change: transform;
}
.hl-axis, .hl-fill { position: absolute; left: 0; bottom: 21px; height: 2px; }
.hl-axis { right: 0; background: var(--separator); }
.hl-fill { width: 0; background: var(--accent); }

.ctl-item { position: relative; flex: 0 0 320px; display: flex; flex-direction: column; padding-bottom: 46px; }
.ctl-item::before {
  content: ''; position: absolute; left: 0; bottom: 14px; z-index: 1;
  width: 16px; height: 16px; border-radius: 50%;
  background: var(--bg); border: 2px solid var(--separator);
  transition: background 0.3s ease, border-color 0.3s ease, transform 0.3s ease;
}
.ctl-card {
  order: 1; width: 300px; padding: 1.1em 1.2em;
  background: var(--card-bg); border: 1px solid var(--card-border); border-radius: var(--radius);
  transition: opacity 0.45s ease, transform 0.45s ease, border-color 0.3s ease;
}
.ctl-date {
  order: 2; margin-top: 18px; white-space: nowrap;
  font-size: 1.2em; font-weight: 700; letter-spacing: -0.02em; color: var(--text-muted);
  transition: color 0.3s ease;
}
.ctl-kind { font-size: 0.68em; font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em; color: var(--accent); }
.ctl-now { margin-left: 0.5em; padding: 0.1em 0.6em; border-radius: 20px; background: var(--accent); color: #fff; font-size: 0.95em; letter-spacing: 0.04em; }
.ctl-title { font-weight: 600; font-size: 1em; color: var(--title); line-height: 1.4; margin-top: 0.2em; }
.ctl-org { font-size: 0.84em; color: var(--text-secondary); margin-top: 0.5em; display: flex; align-items: center; flex-wrap: wrap; gap: 0.3em 0.6em; }
.ctl-org .logo { height: 20px; width: auto; max-width: 90px; margin: 0; }
.ctl-desc { font-size: 0.84em; line-height: 1.6; color: var(--text-secondary); margin: 0.6em 0 0; display: -webkit-box; -webkit-line-clamp: 4; -webkit-box-orient: vertical; overflow: hidden; }

/* upcoming steps are faded; reached ones light up */
.js-hl .ctl-item:not(.reached) .ctl-card { opacity: 0.22; transform: translateY(14px); }
.ctl-item.reached::before { background: var(--accent); border-color: var(--accent); transform: scale(1.15); }
.ctl-item.reached .ctl-date { color: var(--accent); }
.ctl-item.reached .ctl-card { border-color: rgba(var(--accent-rgb), 0.35); }

.ctl-end { flex-basis: 340px; }
.ctl-end .ctl-card { width: 320px; }
.ctl-card .cv-tags { display: none; }
@media (max-height: 720px) { .ctl-desc { font-size: 0.8em; -webkit-line-clamp: 3; } }
.ctl-actions { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 1em; }
.cv-btn {
  display: inline-block; text-decoration: none !important; font: inherit; font-size: 0.85em; font-weight: 600; cursor: pointer;
  padding: 0.5em 1.1em; border-radius: 8px;
  background: var(--accent); color: #fff; border: 1px solid var(--accent);
  transition: background 0.2s ease, color 0.2s ease;
}
.cv-btn:hover { background: var(--accent-hover); border-color: var(--accent-hover); }
.cv-btn--ghost { background: transparent; color: var(--accent); }
.cv-btn--ghost:hover { background: var(--accent-subtle); color: var(--accent); }

/* ══ Synthetic one-page view ══ */
.cvs { position: fixed; inset: 0; top: 67px; z-index: 9999; overflow-y: auto; background: var(--bg); }   /* top is set by the script: just under the menu */
.cvs[hidden] { display: none; }
.cvs-inner { max-width: 820px; margin: 0 auto; padding: 0 1.5em 4em; }
.cvs-actions { position: sticky; top: 0; z-index: 1; display: flex; justify-content: flex-end; gap: 8px; padding: 14px 0; background: var(--bg); }
.cvs-name { font-size: 1.9em; font-weight: 700; letter-spacing: -0.02em; margin: 0; }
.cvs-tagline { color: var(--text-secondary); margin: 0.3em 0 1.2em; }
.cvs h3 { font-size: 0.78em; text-transform: uppercase; letter-spacing: 0.1em; color: var(--accent); border-bottom: 1px solid var(--separator); padding-bottom: 0.3em; margin: 1.6em 0 0.6em; }
.cvs-row { display: grid; grid-template-columns: 150px 1fr; gap: 1em; padding: 0.3em 0; font-size: 0.9em; line-height: 1.55; color: var(--text); }
.cvs-row > span { color: var(--text-muted); font-size: 0.92em; }

@media (max-width: 700px) {
  .ctl-item { flex-basis: 260px; }
  .ctl-card, .ctl-end .ctl-card { width: 240px; }
  .ctl-end { flex-basis: 280px; }
  .cvs-row { grid-template-columns: 1fr; gap: 0; }
}

</style>

<div class="strip-wrapper">
<div class="strip-content">
<div class="hl" id="hl">
<div class="hl-stage" id="hlStage">
<div class="hl-hint">Scroll down &darr;</div>
<div class="hl-track" id="hlTrack">
<div class="hl-axis"></div>
<div class="hl-fill" id="hlFill"></div>
<div class="ctl-item ctl-down" data-kind="Education">
  <div class="ctl-date">2018 – 2020</div>
  <div class="ctl-card">
    <div class="ctl-kind">Education</div>
    <div class="ctl-title">CUPGE, Computer Science &amp; Engineering</div>
    <div class="ctl-org"><img class="logo" src="{{ base_path }}/images/logos/esir.png" alt="">ESIR, Rennes</div>
    <p class="ctl-desc">Preparatory cycle, ranked <strong>4th / 45</strong>.</p>
    
  </div>
</div>

<div class="ctl-item ctl-up" data-kind="Education">
  <div class="ctl-date">2020 – 2023</div>
  <div class="ctl-card">
    <div class="ctl-kind">Education</div>
    <div class="ctl-title">M.Ing., Electronic &amp; Computer Engineering</div>
    <div class="ctl-org"><img class="logo" src="{{ base_path }}/images/logos/insa-rennes.png" alt="">INSA Rennes</div>
    <p class="ctl-desc">Embedded systems, signal processing, image analysis, AI (CNN, transfer learning, GANs), VHDL, real-time systems.</p>
    <div class="cv-tags"><span class="cv-tag">C/C++</span><span class="cv-tag">Signal Processing</span></div>
  </div>
</div>


<div class="ctl-item ctl-down" data-kind="Experience">
  <div class="ctl-date">Jun – Aug 2021</div>
  <div class="ctl-card">
    <div class="ctl-kind">Experience</div>
    <div class="ctl-title">Video Research Intern</div>
    <div class="ctl-org"><img class="logo" src="{{ base_path }}/images/logos/harmonic.png" alt="">Harmonic &middot; France</div>
    <p class="ctl-desc">Impact of AI-based upscaling followed by downscaling on perceived quality and H.264/H.265 encoding performance.</p>
    <div class="cv-tags"><span class="cv-tag">Super-resolution</span><span class="cv-tag">Perceptual Quality</span></div>
  </div>
</div>


<div class="ctl-item ctl-up" data-kind="Experience">
  <div class="ctl-date">May – Aug 2022</div>
  <div class="ctl-card">
    <div class="ctl-kind">Experience</div>
    <div class="ctl-title">Video Research Intern</div>
    <div class="ctl-org"><img class="logo" src="{{ base_path }}/images/logos/haivision.png" alt="">Haivision &middot; Rennes, France</div>
    <p class="ctl-desc">AV1 / VP9 transcoding evaluation (VMAF, PSNR, BD-Rate), a performance analysis tool on GStreamer / libx264, and ML for content-aware H.264 preset prediction.</p>
    <div class="cv-tags"><span class="cv-tag">AV1</span><span class="cv-tag">VP9</span><span class="cv-tag">Python</span></div>
  </div>
</div>


<div class="ctl-item ctl-down" data-kind="Education">
  <div class="ctl-date">Sep 2022 – Jan 2023</div>
  <div class="ctl-card">
    <div class="ctl-kind">Education</div>
    <div class="ctl-title">Exchange semester, Aerospace &amp; Aeronautical Engineering</div>
    <div class="ctl-org"><img class="logo" src="{{ base_path }}/images/logos/ets-montreal.svg" alt="">ÉTS Montréal &middot; Canada</div>
    <p class="ctl-desc">Fly-by-wire systems, video communication systems, DSP architecture, introduction to avionics.</p>
    
  </div>
</div>


<div class="ctl-item ctl-up" data-kind="Experience">
  <div class="ctl-date">Jan – Jul 2023</div>
  <div class="ctl-card">
    <div class="ctl-kind">Experience</div>
    <div class="ctl-title">Video Codec Research Intern</div>
    <div class="ctl-org"><img class="logo" src="{{ base_path }}/images/logos/mediakind.svg" alt="">MediaKind &middot; Cesson-Sévigné, France</div>
    <p class="ctl-desc">Fast VVC/HEVC intra/inter partitioning: a prediction model for the optimal split pattern of a coding unit, reducing encoding complexity.</p>
    <div class="cv-tags"><span class="cv-tag">H.266 / VVC</span><span class="cv-tag">HEVC</span><span class="cv-tag">C++</span></div>
  </div>
</div>


<div class="ctl-item ctl-down" data-kind="Education &amp; Experience">
  <div class="ctl-date">2023 – present</div>
  <div class="ctl-card">
    <div class="ctl-kind">Education &amp; Experience</div>
    <div class="ctl-title">Ph.D., Learned Video Downscaling</div>
    <div class="ctl-org"><img class="logo" src="{{ base_path }}/images/logos/univ-rennes.png" alt=""><img class="logo" src="{{ base_path }}/images/logos/inria.png" alt=""><img class="logo" src="{{ base_path }}/images/logos/mediakind.svg" alt="">Université de Rennes &middot; INRIA &middot; MediaKind (CIFRE)</div>
    <p class="ctl-desc">Surrogate gradients for end-to-end training through non-differentiable codecs (H.264, VVC), with up to <strong>−23.59%</strong> BD-Rate gains.</p>
    <div class="cv-tags"><span class="cv-tag">PyTorch / TensorFlow</span><span class="cv-tag">Differentiable programming</span><span class="cv-tag">ABR Streaming</span></div>
  </div>
</div>


<div class="ctl-item ctl-up" data-kind="Teaching">
  <div class="ctl-date">Mar 2024 – Jun 2025</div>
  <div class="ctl-card">
    <div class="ctl-kind">Teaching</div>
    <div class="ctl-title">Part-time Lecturer</div>
    <div class="ctl-org"><img class="logo" src="{{ base_path }}/images/logos/univ-rennes.png" alt="">Université de Rennes &middot; ESIR, ISTIC, M2 EEEA</div>
    <p class="ctl-desc">Video compression basics (ACV), image &amp; entropy coding, AI &amp; data science, Python / C++ programming. Fall 2025: AI tools and coding tools, M2 SIVOS.</p>
    
  </div>
</div>


<div class="ctl-item ctl-down" data-kind="Experience">
  <div class="ctl-date">Nov 2026 – Feb 2027</div>
  <div class="ctl-card">
    <div class="ctl-kind">Experience <span class="ctl-now">Now</span></div>
    <div class="ctl-title">PhD Intern, Deep Learning for Video Compression</div>
    <div class="ctl-org"><img class="logo" src="{{ base_path }}/images/logos/disney-research.png" alt="">Disney Research|Studios &middot; Zurich, Switzerland</div>
    <p class="ctl-desc">Research internship on deep learning methods for video compression.</p>
    <div class="cv-tags"><span class="cv-tag">Deep Learning</span><span class="cv-tag">Video Compression</span></div>
  </div>
</div>


<div class="ctl-item ctl-up ctl-end" data-reach="0.92">
  <div class="ctl-date">Overview</div>
  <div class="ctl-card">
    <div class="ctl-kind">Full picture</div>
    <div class="ctl-title">Everything on one page</div>
    <p class="ctl-desc">A synthetic view of my education, experience and skills.</p>
    <div class="ctl-actions">
      <button type="button" class="cv-btn" id="openSummary">Synthetic view</button>
      <a class="cv-btn cv-btn--ghost" href="{{ base_path }}/files/Esteban_Pesnel_CV.pdf" download="Esteban_Pesnel_CV.pdf">Download CV (PDF)</a>
    </div>
  </div>
</div>
</div>
</div>
</div>

<div class="cvs" id="cvSummary" role="dialog" aria-modal="true" aria-label="Synthetic CV" hidden>
<div class="cvs-inner">
  <div class="cvs-actions">
    <a class="cv-btn" href="{{ base_path }}/files/Esteban_Pesnel_CV.pdf" download="Esteban_Pesnel_CV.pdf">Download PDF</a>
    <button type="button" class="cv-btn cv-btn--ghost" id="closeSummary">Close</button>
  </div>
  <h2 class="cvs-name">Esteban Pesnel</h2>
  <p class="cvs-tagline">PhD student in video compression &amp; deep learning &middot; PhD intern at Disney Research|Studios, Zurich</p>

  <h3>Experience</h3>
  <div class="cvs-row"><span>Nov 2026 – Feb 2027</span><div><strong>PhD Intern</strong>, Disney Research|Studios, Zurich. Deep learning for video compression.</div></div>
  <div class="cvs-row"><span>2023 – present</span><div><strong>PhD Researcher</strong>, MediaKind &amp; INRIA CompACT, Rennes (CIFRE). Surrogate gradients for end-to-end training through non-differentiable codecs (H.264, VVC); up to −23.59% BD-Rate.</div></div>
  <div class="cvs-row"><span>Mar 2024 – Jun 2025</span><div><strong>Part-time Lecturer</strong>, Université de Rennes (ESIR, ISTIC, M2 EEEA).</div></div>
  <div class="cvs-row"><span>Jan – Jul 2023</span><div><strong>Video Codec Research Intern</strong>, MediaKind. Fast VVC/HEVC partitioning.</div></div>
  <div class="cvs-row"><span>May – Aug 2022</span><div><strong>Video Research Intern</strong>, Haivision. AV1 / VP9 transcoding evaluation, ML preset prediction.</div></div>
  <div class="cvs-row"><span>Jun – Aug 2021</span><div><strong>Video Research Intern</strong>, Harmonic. AI upscaling and perceived quality.</div></div>

  <h3>Education</h3>
  <div class="cvs-row"><span>2023 – present</span><div><strong>Ph.D.</strong>, Université de Rennes / INRIA. <em>Learned video downscaling for end-to-end Rate-Distortion optimization of video streaming systems.</em></div></div>
  <div class="cvs-row"><span>Sep 2022 – Jan 2023</span><div><strong>Exchange semester</strong>, Aerospace Engineering, ÉTS Montréal.</div></div>
  <div class="cvs-row"><span>2020 – 2023</span><div><strong>M.Ing.</strong>, Electronic &amp; Computer Engineering, INSA Rennes.</div></div>
  <div class="cvs-row"><span>2018 – 2020</span><div><strong>CUPGE</strong>, Computer Science &amp; Engineering, ESIR Rennes (4th / 45).</div></div>

  <h3>Skills</h3>
  <div class="cvs-row"><span>Programming</span><div>Python, C / C++, PyTorch / TensorFlow, VHDL</div></div>
  <div class="cvs-row"><span>Video</span><div>H.264 / AVC, H.265 / HEVC, H.266 / VVC, AV1 / VP9, ABR streaming, bitrate ladder</div></div>
  <div class="cvs-row"><span>ML</span><div>Deep learning, CNN / U-Net, differentiable programming, surrogate gradients</div></div>
  <div class="cvs-row"><span>Languages</span><div>French (native), English (TOEIC 935 / 990), Spanish (professional)</div></div>
</div>
</div>
</div>
</div>

<script>
(function () {
  var hl = document.getElementById('hl'),
      stage = document.getElementById('hlStage'),
      track = document.getElementById('hlTrack'),
      fill = document.getElementById('hlFill'),
      masthead = document.querySelector('.masthead');
  if (!hl || !stage || !track) return;
  var items = Array.prototype.slice.call(track.querySelectorAll('.ctl-item'));
  var READ_AT = 0.4, dist = 0, stickTop = 80;
  document.documentElement.classList.add('js-hl');

  function measure() {
    /* The stage fills the free area between the fixed menu and the fixed footer bar, full
       viewport width, and the axis is in its vertical middle: blank space above = below.
       It is pinned where it already sits, so the first pixel of scroll moves the timeline. */
    hl.style.marginTop = '0px';
    stage.style.marginLeft = '0px';
    var mh = masthead ? masthead.offsetHeight : 70;
    var footer = document.querySelector('.page__footer');   /* parsed after this script */
    var fh = footer ? footer.offsetHeight : 0;
    var natural = hl.getBoundingClientRect().top + window.scrollY;
    hl.style.marginTop = (mh - natural) + 'px';
    stickTop = mh;
    document.body.style.paddingBottom = fh + 'px';   /* page ends exactly when the timeline does */
    stage.style.top = stickTop + 'px';
    stage.style.height = (window.innerHeight - stickTop - fh) + 'px';
    stage.style.width = document.documentElement.clientWidth + 'px';
    stage.style.marginLeft = (-hl.getBoundingClientRect().left) + 'px';
    dist = Math.max(0, track.scrollWidth - stage.clientWidth);
    hl.style.height = (dist + stage.offsetHeight) + 'px';   /* 1px of scroll = 1px sideways */
    update();
  }
  function update() {
    var scrolled = Math.max(0, Math.min(dist, stickTop - hl.getBoundingClientRect().top));
    track.style.transform = 'translate3d(' + (-scrolled) + 'px,0,0)';
    hl.classList.toggle('started', scrolled > 20);
    var rx = stage.clientWidth * READ_AT;
    fill.style.width = Math.min(track.scrollWidth, scrolled + rx) + 'px';
    var sl = stage.getBoundingClientRect().left;
    items.forEach(function (el) {
      var at = el.dataset.reach ? stage.clientWidth * parseFloat(el.dataset.reach) : rx;
      el.classList.toggle('reached', scrolled >= dist - 4 || el.getBoundingClientRect().left - sl < at);
    });
  }
  var ticking = false;
  function onScroll() {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () { update(); ticking = false; });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', measure);
  window.addEventListener('load', measure);
  measure();

  /* Synthetic one-page view */
  var sum = document.getElementById('cvSummary');
  function openSummary() { sum.style.top = (masthead ? masthead.offsetHeight : 67) + 'px'; sum.hidden = false; sum.scrollTop = 0; document.documentElement.style.overflow = 'hidden'; }
  function closeSummary() { sum.hidden = true; document.documentElement.style.overflow = ''; }
  document.getElementById('openSummary').addEventListener('click', openSummary);
  document.getElementById('closeSummary').addEventListener('click', closeSummary);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !sum.hidden) closeSummary(); });
})();
</script>
