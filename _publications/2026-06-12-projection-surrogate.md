---
layout: single
collection: publications
category: conferences
permalink: /publication/projection-surrogate
title: "A Projection-Based Surrogate Gradient Interpretation for Neural Codec Wrappers"
excerpt: 'Reinterpreting surrogate gradients as first-order local codec approximations, enabling full neural wrapping with up to -23.59% BD-Rate gains.'
date: 2026-06-12
venue: 'Accepted at IEEE MMSP 2026'
paperurl: 'https://hal.science/hal-05653605v1'
author_profile: false
publisher_logo: "logos/ieee-sps.png"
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
  <div class="sp-hero-venue">Accepted (Oral) · IEEE MMSP 2026</div>
  <div class="sp-hero-title">
    A <em>Projection-Based</em> Surrogate Gradient Interpretation<br/>for Neural Codec Wrappers
  </div>
  <div class="sp-authors">
    <span class="me">Esteban Pesnel</span><sup>*†</sup>,
    Julien Le Tanou<sup>*</sup>,
    Michael Ropert<sup>*</sup>,
    Aline Roumy<sup>†</sup>,
    Thomas Maugey<sup>†</sup>
  </div>
  <div class="sp-affiliations">
    <sup>*</sup>MediaKind, Rennes, France &nbsp;&nbsp;
    <sup>†</sup>INRIA, Rennes, France - team COMPACT
  </div>
  <div class="sp-tags">
    <span class="sp-tag">Neural Wrappers</span>
    <span class="sp-tag">End-to-end Optimization</span>
    <span class="sp-tag">Codec Modeling</span>
    <span class="sp-tag">Surrogate Gradient</span>
  </div>
  <div class="sp-buttons">
    <a class="sp-btn sp-btn-primary" href="https://hal.science/hal-05653605v1" target="_blank">HAL preprint</a>
  </div>
</div>

<!-- ════════════ ABSTRACT ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Abstract</div>
<div class="sp-abstract">
Neural wrappers are learned pre- and postprocessing networks designed to enhance the performance of conventional video codecs. Although these approaches can significantly improve compression efficiency, training them remains challenging due to the non-differentiability of video codecs, which arises from the multiple discrete decisions involved in the encoding process. Surrogate gradients have recently emerged as an effective solution for enabling end-to-end learning with conventional codecs. They offer two main advantages: they avoid training an additional network to mimic the codec, and they can improve compression performance. In particular, the recently proposed SCALED method, which leverages the true compression error, has shown strong results for training neural pre-processors such as downscalers. However, this SCALED gradient was originally introduced as a reparameterization trick, which limits its interpretability. In this paper, we show that this surrogate gradient can be interpreted as a <strong>first-order local approximation of the video codec</strong>, providing insight into its effectiveness. We further demonstrate that it is effective not only for learning downscaling operations, but also for the more challenging task of full neural wrapping with pre- and post-processing networks. Finally, we show that the approach generalizes well across different video codecs, quality factors, and tasks, including multiple downscaling ratios, yielding <strong>BD-Rate (PSNR) reductions of up to -23.59% on x264 and -20.07% on VVenC</strong> relative to standard resampling baselines.
</div>
</div>

<!-- ════════════ METHOD ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Key Idea: Modeling the Codec as a Projection</div>

<p>A video codec \(\phi\) can be decomposed as an identity mapping plus a compression error \(\boldsymbol{\epsilon}\):</p>

<div class="sp-eq">
$$\boldsymbol{\hat{y}} = \phi(\boldsymbol{y}) = \boldsymbol{y} + \boldsymbol{\epsilon}$$
<div class="sp-eq-label">Codec decomposition</div>
</div>

<p>Since \(\phi\) is non-differentiable, we need a tractable approximation for backpropagation. We observe empirically that real codecs are <strong>approximately idempotent</strong> (\(\phi^2 \approx \phi\)), <strong>intensity-shift invariant</strong> (\(\phi(\boldsymbol{y}+\delta\boldsymbol{1}) \approx \phi(\boldsymbol{y})+\delta\boldsymbol{1}\)), and that their <strong>centered compression error is orthogonal to the codec output</strong> (\((\boldsymbol{\epsilon}-\bar{\boldsymbol{\epsilon}})^T\boldsymbol{\hat{y}} \approx 0\)). These properties suggest modeling \(\phi\) as a <strong>linear projection</strong> \(\mathbf{P}\), characterized by a projection direction \(\boldsymbol{u}\) and a subspace vector \(\boldsymbol{v}\):</p>

<div class="sp-eq">
$$\hat{\phi}(\boldsymbol{y}) = \mathbf{P}\boldsymbol{y} = \left(\mathbf{I} - \frac{\boldsymbol{u}\,\boldsymbol{v}^T}{\boldsymbol{v}^T\boldsymbol{u}}\right)\boldsymbol{y}$$
<div class="sp-eq-label">Linear projection model of the codec</div>
</div>

<p>The projection direction is naturally \(\boldsymbol{u} = \boldsymbol{\epsilon}\) (the codec shifts the input by the error vector). Intensity-shift invariance requires \(\boldsymbol{v}\) to be zero-mean, and minimizing the MSE between the true codec and its projection model yields \(\boldsymbol{v}^* = \boldsymbol{\epsilon} - \bar{\boldsymbol{\epsilon}}\) (the centered compression error), which satisfies the orthogonality constraint. The resulting <strong>MSE-optimal projector</strong> and its Jacobian are:</p>

<div class="sp-eq">
$$\mathbf{J}_{\text{Proj}} = \mathbf{I} - \frac{\boldsymbol{\epsilon}\,(\boldsymbol{\epsilon} - \bar{\boldsymbol{\epsilon}})^T}{N\,\sigma^2_{\boldsymbol{\epsilon}}} = \mathbf{J}_{\text{SCALED}}$$
<div class="sp-eq-label">Projection-based surrogate Jacobian = SCALED gradient</div>
</div>

<p>This Jacobian is exactly equal to the SCALED surrogate gradient from <a href="{{ site.baseurl }}/publication/scaled">our previous work</a>. This projection-based interpretation explains <em>why</em> SCALED works: its eigenvalues are bounded in \(\{0, 1\}\), preventing gradient explosion; it adapts instantly to any codec or quality setting (zero-shot); and it relies on true compression errors rather than learned approximations.</p>
</div>

<!-- ════════════ KEY RESULTS ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Key Results</div>

<div class="sp-results">
  <div class="sp-result sp-result-a">
    <div class="val">-23.59%</div>
    <div class="lbl">BD-Rate PSNR<br/>on x264</div>
  </div>
  <div class="sp-result sp-result-b">
    <div class="val">-20.07%</div>
    <div class="lbl">BD-Rate PSNR<br/>on VVenC</div>
  </div>
  <div class="sp-result sp-result-c">
    <div class="val">2 codecs</div>
    <div class="lbl">x264 & VVenC<br/>validated</div>
  </div>
</div>
</div>

<!-- ════════════ CONTRIBUTIONS ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Contributions</div>
<div class="sp-grid">
  <div class="sp-card">
    <strong>New interpretation</strong>
    Reinterprets the SCALED surrogate gradient as a first-order local approximation of the codec.
  </div>
  <div class="sp-card">
    <strong>Beyond downscaling</strong>
    Extends surrogate gradient training from downscaling-only to full neural codec wrappers (pre + post processing).
  </div>
  <div class="sp-card">
    <strong>Multi-codec validation</strong>
    Demonstrated on both x264 (H.264) and VVenC (VVC/H.266) with large BD-Rate improvements.
  </div>
</div>
</div>

<div class="sp-publisher">
  <span>Accepted by</span>
  <img src="{{ base_path }}/images/logos/ieee-sps.png" alt="IEEE Signal Processing Society" />
</div>

</div><!-- end .sp -->
