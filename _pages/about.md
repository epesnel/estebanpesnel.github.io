---
permalink: /
title: "Esteban Pesnel's homepage"
description: "PhD in Video Compression & Deep Learning. Research on neural codec wrappers, surrogate gradients, and ABR streaming. PhD intern at Disney Research|Studios, Zurich. INRIA CompACT & MediaKind, Rennes."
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


<!-- ══════════════ INTRO ══════════════ -->
<div class="intro-card">
  <p>I received my PhD in December 2026 from <strong>Université de Rennes</strong>, prepared jointly at <strong>INRIA</strong> (team CompACT) and <strong>MediaKind</strong> in Rennes, France. My research sits at the intersection of deep learning and video compression - designing neural networks that make standard codecs more efficient.</p>
  <p>Before starting my PhD, I graduated from <strong>INSA Rennes</strong> in electronics &amp; computer engineering, with an exchange semester in aerospace engineering at <strong>ÉTS Montréal</strong>.</p>
  <p>I'm currently a <strong>PhD intern at Disney Research|Studios</strong> in Zurich, Switzerland, working on deep-learning-based video processing in the context of AOM (AV2).</p>
</div>

{% assign st = site.data.scholar %}
{% if st and st.citations %}
<p class="stats-line">
  Citations <strong>{{ st.citations }}</strong>
  &nbsp;·&nbsp; h-index <strong>{{ st.h_index }}</strong>
  {% if st.i10_index %}&nbsp;·&nbsp; i10-index <strong>{{ st.i10_index }}</strong>{% endif %}
  <span class="stats-src">(<a href="{{ st.url }}" target="_blank">{{ st.source }}</a>, {{ st.updated | date: "%b %Y" }})</span>
</p>
{% endif %}

<!-- ══════════════ RESEARCH TOPICS ══════════════ -->
<div class="hs">Research Focus</div>

<div class="topic-grid">
  <div class="topic-item">Codec-aware neural optimization</div>
  <div class="topic-item">ABR streaming</div>
  <div class="topic-item">Neural codec wrappers</div>
  <div class="topic-item">Differentiable codec modeling</div>
  <div class="topic-item">Rate-distortion optimization</div>
  <div class="topic-item">Lightweight architecture</div>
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

<!-- ══════════════ SERVICE ══════════════ -->
<div class="hs">Academic Service</div>

<ul class="service-list">
  <li><strong>Session Chair</strong>, Video Streaming and Delivery, IEEE VCIP 2026, Singapore</li>
  <li><strong>Reviewer</strong>, IEEE ICASSP 2027</li>
  <li><strong>Reviewer</strong>, IEEE ICIP 2026</li>
</ul>

<!-- ══════════════ NEWS / TIMELINE ══════════════ -->
<div class="hs">Recent Activities</div>

<div class="timeline">

  <div class="timeline-item">
    <div class="timeline-date">Dec 2026</div>
    <div class="timeline-content">
      <span class="timeline-where">Submitted to IEEE TIP</span>
      New preprint, submitted to <strong>IEEE Transactions on Image Processing</strong>: <strong>Beyond Upscaler Awareness: An Effective-Filter Analysis of Codec-Aware Downscaling</strong> - what does a learned downscaler compute once the codec is in its training loop? We read its exact per-pixel filters from the network Jacobian and show how the codec bends them away from the pseudoinverse of the upscaler.
      <span class="timeline-pill">Preprint</span>
      <span class="timeline-pill">Submitted</span><br/>
      <a href="{{ site.baseurl }}/files/beyond-upscaler-awareness.pdf" target="_blank">PDF</a>
      &nbsp;·&nbsp;
      <a href="{{ site.baseurl }}/files/beyond-upscaler-awareness-supp.pdf" target="_blank">Supplementary</a>
      &nbsp;·&nbsp;
      <a href="{{ site.baseurl }}/publication/beyond-upscaler-awareness">Details</a>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">Dec 2026</div>
    <div class="timeline-content">
      <span class="timeline-where">VCIP 2026, Singapore</span>
      Presented <strong>LoResNet: Light Codec-Aware Downscaling via Latent Distillation for Real-Time ABR Streaming</strong> at IEEE VCIP 2026 at SUTD, Singapore, on December 15.
      <span class="timeline-pill">Talk</span>
      <span class="timeline-pill">Slides</span><br/>
      <a href="{{ site.baseurl }}/images/slides-vcip2026.pdf" target="_blank">Slides (PDF)</a>
      &nbsp;·&nbsp;
      <a href="{{ site.baseurl }}/publication/loresnet">Details</a>
      &nbsp;·&nbsp;
      <a href="{{ site.baseurl }}/talks/">Talks</a>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">Dec 2026</div>
    <div class="timeline-content">
      <span class="timeline-where">Université de Rennes</span>
      Obtained my <strong>PhD</strong> on December 2: <em>Learned video downscaling for end-to-end Rate-Distortion optimization of video streaming systems</em>, prepared at INRIA (team CompACT) and MediaKind.
      <span class="timeline-pill">PhD</span>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">Nov 2026</div>
    <div class="timeline-content">
      <span class="timeline-where">Disney Research|Studios, Zurich</span>
      Started a <strong>PhD internship at Disney Research|Studios</strong> in Zurich, Switzerland, working on deep-learning-based video processing in the context of AOM (AV2).
      <span class="timeline-pill">Internship</span>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">Sep 2026</div>
    <div class="timeline-content">
      <span class="timeline-where">MMSP 2026, Istanbul</span>
      Presented <strong>A Projection-Based Surrogate Gradient Interpretation for Neural Codec Wrappers</strong> (oral) at IEEE MMSP 2026 in Istanbul, Türkiye.
      <span class="timeline-pill">Oral</span>
      <span class="timeline-pill">Slides</span><br/>
      <a href="{{ site.baseurl }}/images/slides-mmsp2026.pdf" target="_blank">Slides (PDF)</a>
      &nbsp;·&nbsp;
      <a href="{{ site.baseurl }}/publication/projection-surrogate">Details</a>
      &nbsp;·&nbsp;
      <a href="{{ site.baseurl }}/talks/">Talks</a>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">Sep 2026</div>
    <div class="timeline-content">
      <span class="timeline-where">VCIP 2026</span>
      Paper accepted at <strong>IEEE VCIP 2026</strong>: <em>LoResNet: Light Codec-Aware Downscaling via Latent Distillation for Real-Time ABR Streaming</em> - lightweight codec-aware downscalers distilled for real-time CPU deployment, with up to −8.77% BD-Rate PSNR gains.
      <span class="timeline-pill">Accepted</span><br/>
      <a href="https://hal.science/hal-05749683" target="_blank">HAL preprint</a>
      &nbsp;·&nbsp;
      <a href="{{ site.baseurl }}/publication/loresnet">Details</a>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">Jun 2026</div>
    <div class="timeline-content">
      <span class="timeline-where">MMSP 2026</span>
      Paper accepted (oral) at <strong>IEEE MMSP 2026</strong>: <em>A Projection-Based Surrogate Gradient Interpretation for Neural Codec Wrappers</em> - extending surrogate gradients to full neural wrapping with up to −23.59% BD-Rate gains.
      <span class="timeline-pill">Accepted</span>
      <span class="timeline-pill">Oral</span><br/>
      <a href="https://hal.science/hal-05653605v1" target="_blank">HAL preprint</a>
      &nbsp;·&nbsp;
      <a href="{{ site.baseurl }}/publication/projection-surrogate">Details</a>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">Dec 2025</div>
    <div class="timeline-content">
      <span class="timeline-where">PCS 2025, Aachen</span>
      Presented <strong>SCALED</strong> at the Picture Coding Symposium 2025 !
      <span class="timeline-pill">Conference paper</span>
      <span class="timeline-pill">Poster</span><br/>
      <a href="https://arxiv.org/pdf/2602.00198" target="_blank">PDF</a>
      &nbsp;·&nbsp;
      <a href="{{ site.baseurl }}/publication/scaled">Details</a>
      &nbsp;·&nbsp;
      <a href="{{ site.baseurl }}/talks/">Poster</a>
    </div>
  </div>

  <div class="timeline-item">
    <div class="timeline-date">Jun 2025</div>
    <div class="timeline-content">
      <span class="timeline-where">Side project</span>
      Released <strong><a href="https://epesnel.github.io/net.sketch.io/" target="_blank">net.sketch.io</a></strong> - a browser-based TF/Keras architecture visualizer. Paste Python code, get a publication-ready diagram with MACs heatmaps and live parameter editing. No backend needed.
      <span class="timeline-pill">Open source</span>
      <span class="timeline-pill">Web tool</span><br/>
      <a href="https://epesnel.github.io/net.sketch.io/" target="_blank">Try it</a>
      &nbsp;·&nbsp;
      <a href="https://github.com/epesnel/net.sketch.io" target="_blank">GitHub</a>
      &nbsp;·&nbsp;
      <a href="{{ site.baseurl }}/projects/">Projects</a>
    </div>
  </div>

</div>
