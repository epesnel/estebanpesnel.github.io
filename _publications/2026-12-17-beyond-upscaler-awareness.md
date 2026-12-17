---
layout: single
collection: publications
category: manuscripts
permalink: /publication/beyond-upscaler-awareness
title: "Beyond Upscaler Awareness: An Effective-Filter Analysis of Codec-Aware Downscaling"
excerpt: 'What does a learned downscaler compute once the codec is in its training loop? Reading its exact per-pixel filters reveals a content-adaptive, near one-parameter family whose cutoff drops with the QP.'
date: 2026-12-17
venue: 'Submitted to IEEE Transactions on Image Processing'
paperurl: '/files/beyond-upscaler-awareness.pdf'
author_profile: false
---

{% include base_path %}

<script>
MathJax = {
  tex: {
    inlineMath: [['$', '$'], ['\\(', '\\)']],
    displayMath: [['$$', '$$'], ['\\[', '\\]']],
    processEscapes: true
  }
};
</script>


<div class="sp">

<!-- ════════════ HERO ════════════ -->
<div class="sp-hero">
  <div class="sp-hero-logos">
    <img src="{{ base_path }}/images/logos/inria.png" alt="INRIA" />
    <img src="{{ base_path }}/images/logos/mediakind.svg" alt="MediaKind" />
  </div>
  <div class="sp-hero-venue">Preprint · Submitted to IEEE Transactions on Image Processing · December 2026</div>
  <div class="sp-hero-title">
    <em>Beyond Upscaler Awareness</em>: An Effective-Filter<br/>Analysis of Codec-Aware Downscaling
  </div>
  <div class="sp-authors">
    <span class="me">Esteban Pesnel</span><sup>*†</sup>,
    Julien Le Tanou<sup>*</sup>,
    Michaël Ropert<sup>*</sup>,
    Thomas Maugey<sup>†</sup>,
    Aline Roumy<sup>†</sup>
  </div>
  <div class="sp-affiliations">
    <sup>*</sup>MediaKind, Rennes, France &nbsp;&nbsp;
    <sup>†</sup>INRIA, Rennes, France - team COMPACT
  </div>
  <div class="sp-tags">
    <span class="sp-tag">Codec-Aware Downscaling</span>
    <span class="sp-tag">Effective Filters</span>
    <span class="sp-tag">Interpretability</span>
    <span class="sp-tag">ABR Streaming</span>
    <span class="sp-tag">x264 / x265 / VVenC</span>
  </div>
  <div class="sp-buttons">
    <a class="sp-btn sp-btn-primary" href="{{ base_path }}/files/beyond-upscaler-awareness.pdf" target="_blank">PDF</a>
    <a class="sp-btn sp-btn-secondary" href="{{ base_path }}/files/beyond-upscaler-awareness-supp.pdf" target="_blank">Supplementary</a>
  </div>
</div>

<!-- ════════════ ABSTRACT ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Abstract</div>
<div class="sp-abstract">
Adaptive bitrate (ABR) streaming downscales each video before encoding, usually with fixed filters that ignore the client upscaler and the codec. We ask what a learned downscaler learns when the codec is in its training loop. Without compression, we prove that the <strong>pseudoinverse of a fixed linear upscaler</strong> minimizes the mean squared error among all downscalers, linear or not. Training bias-free networks makes each output pixel an <strong>exact linear filter of the input</strong>, read from the network Jacobian. Without a codec, the network converges to a nearly fixed filter whose mean lies within 0.3% of the pseudoinverse. Trained through the real encoder with an analytic surrogate gradient, it becomes content-adaptive: its <strong>cutoff frequency drops as the quantization parameter increases</strong>, more with x264 than with VVenC, and more in flat regions than on edges and textures. A single principal direction, aligned with the cutoff, carries at least 69% of the filter variance, so the learned operator is close to a <strong>one-parameter family of filters</strong>. With x264, x265, and VVenC and five quality metrics, codec-aware training saves <strong>up to 5.2% PSNR bitrate</strong> over bicubic, while the training-free pseudoinverse remains best for LPIPS.
</div>
</div>

<!-- ════════════ KEY RESULTS ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Key Results</div>
<div class="sp-results">
  <div class="sp-result sp-result-a">
    <div class="val">0.3%</div>
    <div class="lbl">codec-free filter vs<br/>pseudoinverse</div>
  </div>
  <div class="sp-result sp-result-b">
    <div class="val">&ge;69%</div>
    <div class="lbl">filter variance in<br/>one direction</div>
  </div>
  <div class="sp-result sp-result-c">
    <div class="val">-5.2%</div>
    <div class="lbl">PSNR bitrate<br/>vs bicubic</div>
  </div>
  <div class="sp-result sp-result-d">
    <div class="val">3 codecs</div>
    <div class="lbl">x264 · x265 · VVenC<br/>5 quality metrics</div>
  </div>
</div>
</div>

<!-- ════════════ CONTRIBUTIONS ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Contributions</div>
<div class="sp-grid">
  <div class="sp-card">
    <strong>Codec-free bound</strong>
    The pseudoinverse of the upscaler is MSE-optimal among all downscalers, nonlinear ones included: codec-agnostic training can at best rediscover it.
  </div>
  <div class="sp-card">
    <strong>Effective-filter analysis</strong>
    Codec-aware filters depart from the pseudoinverse in a structured way: lower cutoff at higher QP, with x264 more than VVenC, and in flat regions more than on edges.
  </div>
  <div class="sp-card">
    <strong>Multi-encoder benchmark</strong>
    Rate-distortion results with x264, x265 and VVenC, five metrics and convex hulls over four scale factors, linked to how far the filters move.
  </div>
</div>
<p>This work extends our conference papers on <a href="{{ site.baseurl }}/publication/scaled">SCALED</a> and <a href="{{ site.baseurl }}/publication/loresnet">LoResNet</a>.</p>
</div>

</div><!-- end .sp -->
