---
permalink: /
title: "Esteban Pesnel's homepage"
description: "PhD Student in Video Compression & Deep Learning. Research on neural codec wrappers, surrogate gradients, and ABR streaming. PhD intern at Disney Research|Studios, Zurich. INRIA CompACT & MediaKind, Rennes."
author_profile: true
layout: single
mathjax: true
redirect_from:
  - /about/
  - /about.html
---

<script>
MathJax = {
  tex: {
    inlineMath: [['$', '$'], ['\\(', '\\)']],
    displayMath: [['$$', '$$'], ['\\[', '\\]']],
    processEscapes: true
  }
};
</script>

<style>
/* ── Home - Apple-like ── */
.intro-card {
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: var(--radius, 16px);
  padding: 1.6em 1.8em;
  margin-bottom: 2.5em;
  font-size: 0.95em;
  line-height: 1.85;
  color: var(--text);
}
.intro-card p { margin: 0.6em 0 0; }
.intro-thesis {
  font-size: 0.92em; color: var(--heading); margin-bottom: 0.4em;
  font-weight: 600;
}

.topic-grid {
  display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 0.8em; margin: 1em 0 2em;
}
.topic-item {
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: var(--radius-sm, 10px); padding: 0.85em 1.1em;
  font-size: 0.84em; color: var(--text-secondary, #6e6e73); line-height: 1.4;
  display: flex; align-items: center; gap: 0.5em;
  transition: all 0.4s cubic-bezier(0.25,0.46,0.45,0.94);
  position: relative; overflow: hidden;
}
.topic-item::before {
  content: ''; position: absolute; top: 0; left: 0; right: 0; bottom: 0;
  background: transparent;
  pointer-events: none;
}
.topic-item:hover {
  transform: translateY(-3px) scale(1.03);
  box-shadow: none;
  border-color: var(--accent);
  background: var(--card-bg);
  color: var(--text-primary);
}

.hs {
  font-size: 1.3em; font-weight: 700; color: var(--heading);
  letter-spacing: -0.03em;
  border-left: none; padding-left: 0;
  margin: 2.5em 0 1em;
}

.research-card {
  background: var(--card-bg); border: 1px solid var(--card-border);
  border-radius: var(--radius, 16px); padding: 1.8em 2em; margin-bottom: 2em;
}
.research-card p { font-size: 0.95em; line-height: 1.85; color: var(--text); margin: 0 0 1em; }
.research-card p:last-child { margin-bottom: 0; }
.eq-block {
  background: var(--eq-bg);
  border-radius: var(--radius-sm, 10px);
  border-left: none;
  padding: 1em 1.4em;
  margin: 1em 0; overflow-x: auto; text-align: center;
}

/* ── Timeline ── */
.timeline {
  position: relative;
  padding-left: 2.2em;
  margin: 0.5em 0 1.5em;
}
.timeline::before {
  content: '';
  position: absolute; left: 0.72em; top: 0.4em; bottom: 0.4em;
  width: 1px;
  background: var(--separator);
}
.timeline-item {
  position: relative; margin-bottom: 1.8em;
}
.timeline-item::before {
  content: '';
  position: absolute; left: -1.68em; top: 0.4em;
  width: 8px; height: 8px; border-radius: 50%;
  background: var(--accent, #1f5eb8);
}
.timeline-date {
  font-size: 0.76em; font-weight: 600; color: var(--accent, #1f5eb8);
  text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.4em;
}
.timeline-content {
  font-size: 0.92em; line-height: 1.75; color: var(--text);
}
.timeline-content strong { color: var(--heading); }
.timeline-content a { color: var(--accent, #1f5eb8); font-weight: 500; }
.timeline-pill {
  display: inline-block;
  background: var(--pill-bg); color: var(--pill-text);
  border-radius: 20px; padding: 0.15em 0.65em;
  font-size: 0.76em; border: 1px solid var(--pill-border);
  margin: 0 0.15em; vertical-align: middle;
}
</style>

<!-- ══════════════ INTRO ══════════════ -->
<div class="intro-card">
  <p>I'm a PhD student jointly affiliated with <strong>INRIA</strong> (team CompACT) and <strong>MediaKind</strong> in Rennes, France. My research sits at the intersection of deep learning and video compression - designing neural networks that make standard codecs more efficient.</p>
  <p>Before starting my PhD, I graduated from <strong>INSA Rennes</strong> in electronics &amp; computer engineering, with an exchange semester in aerospace engineering at <strong>ÉTS Montréal</strong>.</p>
  <p>I'm currently a <strong>PhD intern at Disney Research|Studios</strong> in Zurich, Switzerland, working on deep learning methods for video compression.</p>
</div>

<!-- ══════════════ RESEARCH TOPICS ══════════════ -->
<div class="hs">Research Focus</div>

<div class="topic-grid">
  <div class="topic-item">🔁 Codec-aware neural optimization</div>
  <div class="topic-item">📡 ABR streaming</div>
  <div class="topic-item">🧠 Neural codec wrappers</div>
  <div class="topic-item">∂ Differentiable codec modeling</div>
  <div class="topic-item">📊 Rate-distortion optimization</div>
  <div class="topic-item">⚡ Lightweight architecture</div>
</div>

<!-- ══════════════ RESEARCH OVERVIEW ══════════════ -->
<div class="hs">Research Overview</div>

<div class="research-card">
<p>My research focuses on <strong>end-to-end rate-distortion optimization</strong> of video streaming systems by learning a neural pre-processing \(f\) and optionally a post-processing \(g\) (which can be learned or fixed, e.g. bicubic) around a standard video codec \(\phi\):</p>

<div class="eq-block">
$$\hat{x} = g\!\bigl(\phi(f(x))\bigr), \qquad \min_{\theta_f,\,\theta_g}\; D(\hat{x}, x) + \lambda\, R\!\bigl(f(x)\bigr)$$
</div>

<p>The central challenge is that conventional codecs (H.264, HEVC, ...) are <strong>non-differentiable</strong> - gradients cannot flow through them, preventing standard backpropagation across the full pipeline. My work explores strategies to overcome this barrier: surrogate gradients, differentiable proxies, and codec-aware training schemes.</p>
</div>

<!-- ══════════════ NEWS / TIMELINE ══════════════ -->
<div class="hs">Recent Activities</div>

<div class="timeline">

  <div class="timeline-item">
    <div class="timeline-date">📝 December 2026 · Submitted to IEEE TIP</div>
    <div class="timeline-content">
      New preprint, submitted to <strong>IEEE Transactions on Image Processing</strong>: <strong>Beyond Upscaler Awareness: An Effective-Filter Analysis of Codec-Aware Downscaling</strong> - what does a learned downscaler compute once the codec is in its training loop? We read its exact per-pixel filters from the network Jacobian and show how the codec bends them away from the pseudoinverse of the upscaler.
      <span class="timeline-pill">Preprint</span>
      <span class="timeline-pill">Submitted</span><br/>
      <a href="/files/beyond-upscaler-awareness.pdf" target="_blank">📄 PDF</a>
      &nbsp;·&nbsp;
      <a href="/files/beyond-upscaler-awareness-supp.pdf" target="_blank">📎 Supplementary</a>
      &nbsp;·&nbsp;
      <a href="/publication/beyond-upscaler-awareness">🔍 Details</a>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">🎤 December 2026 · VCIP 2026, Singapore</div>
    <div class="timeline-content">
      Presented <strong>LoResNet: Light Codec-Aware Downscaling via Latent Distillation for Real-Time ABR Streaming</strong> at IEEE VCIP 2026 at SUTD, Singapore, on December 15.
      <span class="timeline-pill">Talk</span>
      <span class="timeline-pill">Slides</span><br/>
      <a href="/images/slides-vcip2026.pdf" target="_blank">📊 Slides (PDF)</a>
      &nbsp;·&nbsp;
      <a href="/publication/loresnet">🔍 Details</a>
      &nbsp;·&nbsp;
      <a href="/talks/">🎙 Talks</a>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">🏰 November 2026 · Disney Research|Studios, Zurich</div>
    <div class="timeline-content">
      Started a <strong>PhD internship at Disney Research|Studios</strong> in Zurich, Switzerland, working on deep learning for video compression.
      <span class="timeline-pill">Internship</span>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">🎤 September 2026 · MMSP 2026, Istanbul</div>
    <div class="timeline-content">
      Presented <strong>A Projection-Based Surrogate Gradient Interpretation for Neural Codec Wrappers</strong> (oral) at IEEE MMSP 2026 in Istanbul, Türkiye.
      <span class="timeline-pill">Oral</span>
      <span class="timeline-pill">Slides</span><br/>
      <a href="/images/slides-mmsp2026.pdf" target="_blank">📊 Slides (PDF)</a>
      &nbsp;·&nbsp;
      <a href="/publication/projection-surrogate">🔍 Details</a>
      &nbsp;·&nbsp;
      <a href="/talks/">🎙 Talks</a>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">🎉 September 2026 · VCIP 2026</div>
    <div class="timeline-content">
      Paper accepted at <strong>IEEE VCIP 2026</strong>: <em>LoResNet: Light Codec-Aware Downscaling via Latent Distillation for Real-Time ABR Streaming</em> - lightweight codec-aware downscalers distilled for real-time CPU deployment, with up to −8.77% BD-Rate PSNR gains.
      <span class="timeline-pill">Accepted</span><br/>
      <a href="https://hal.science/hal-05749683" target="_blank">📄 HAL preprint</a>
      &nbsp;·&nbsp;
      <a href="/publication/loresnet">🔍 Details</a>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">🎉 June 2026 · MMSP 2026</div>
    <div class="timeline-content">
      Paper accepted (oral) at <strong>IEEE MMSP 2026</strong>: <em>A Projection-Based Surrogate Gradient Interpretation for Neural Codec Wrappers</em> - extending surrogate gradients to full neural wrapping with up to −23.59% BD-Rate gains.
      <span class="timeline-pill">Accepted</span>
      <span class="timeline-pill">Oral</span><br/>
      <a href="https://hal.science/hal-05653605v1" target="_blank">📄 HAL preprint</a>
      &nbsp;·&nbsp;
      <a href="/publication/projection-surrogate">🔍 Details</a>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">🚀 June 2025 · Side project</div>
    <div class="timeline-content">
      Released <strong><a href="https://epesnel.github.io/net.sketch.io/" target="_blank">net.sketch.io</a></strong> - a browser-based TF/Keras architecture visualizer. Paste Python code, get a publication-ready diagram with MACs heatmaps and live parameter editing. No backend needed.
      <span class="timeline-pill">Open source</span>
      <span class="timeline-pill">Web tool</span><br/>
      <a href="https://epesnel.github.io/net.sketch.io/" target="_blank">🔗 Try it</a>
      &nbsp;·&nbsp;
      <a href="https://github.com/epesnel/net.sketch.io" target="_blank">📦 GitHub</a>
      &nbsp;·&nbsp;
      <a href="/projects/">📋 Projects</a>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">🇩🇪 December 2025 · PCS 2025, Aachen</div>
    <div class="timeline-content">
      Presented <strong>SCALED</strong> at the Picture Coding Symposium 2025 !
      <span class="timeline-pill">Conference paper</span>
      <span class="timeline-pill">Poster</span><br/>
      <a href="https://arxiv.org/pdf/2602.00198" target="_blank">📄 PDF</a>
      &nbsp;·&nbsp;
      <a href="/publication/scaled">🔍 Details</a>
      &nbsp;·&nbsp;
      <a href="/talks/">🖼 Poster</a>
    </div>
  </div>

</div>
