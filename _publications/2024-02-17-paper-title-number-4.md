---
layout: single
collection: publications
category: conferences
permalink: /publication/scaled
title: "SCALED: Surrogate-gradient for Codec-Aware Learning of Downsampling in ABR Streaming"
excerpt: 'End-to-end training with real non-differentiable video codecs via surrogate gradients.'
date: 2025-12-08
venue: 'Picture Coding Symposium (PCS) 2025'
paperurl: 'https://arxiv.org/pdf/2602.00198'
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
  <div class="sp-hero-venue">PCS 2025 &nbsp;·&nbsp; Aachen, Germany &nbsp;·&nbsp; December 2025</div>
  <div class="sp-hero-title">
    <em>SCALED</em>: Surrogate-gradient for Codec-Aware<br/>Learning of Downsampling in ABR Streaming
  </div>
  <div class="sp-authors">
    <span class="me">Esteban Pesnel</span><sup>*†</sup>,
    Julien Le Tanou<sup>*</sup>,
    Michael Ropert<sup>*</sup>,
    Thomas Maugey<sup>†</sup>,
    Aline Roumy<sup>†</sup>
  </div>
  <div class="sp-affiliations">
    <sup>*</sup>MediaKind, Rennes, France &nbsp;&nbsp;
    <sup>†</sup>INRIA, Rennes, France - team COMPACT
  </div>
  <div class="sp-tags">
    <span class="sp-tag">Video Compression</span>
    <span class="sp-tag">Surrogate Gradients</span>
    <span class="sp-tag">ABR Streaming</span>
    <span class="sp-tag">Deep Learning</span>
    <span class="sp-tag">H.264 / x264</span>
    <span class="sp-tag">Rate-Distortion</span>
  </div>
  <div class="sp-buttons">
    <a class="sp-btn sp-btn-primary" href="https://arxiv.org/pdf/2602.00198" target="_blank">PDF (arXiv)</a>
    <a class="sp-btn sp-btn-secondary" href="https://arxiv.org/abs/2602.00198" target="_blank">arXiv:2602.00198</a>
    <a class="sp-btn sp-btn-secondary" href="https://doi.org/10.1109/PCS65673.2025.11417641" target="_blank">DOI</a>
  </div>
</div>

<!-- ════════════ ABSTRACT ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Abstract</div>
<div class="sp-abstract">
The rapid growth in video consumption has introduced significant challenges to modern streaming architectures. OTT video delivery now predominantly relies on Adaptive Bitrate (ABR) streaming, which dynamically adjusts bitrate and resolution based on client-side constraints such as display capabilities and network bandwidth. This pipeline typically involves downsampling the original high-resolution content, encoding and transmitting it, followed by decoding and upsampling on the client side. Traditionally, these processing stages have been optimized in isolation, leading to suboptimal end-to-end rate-distortion (R-D) performance. The advent of deep learning has spurred interest in jointly optimizing the ABR pipeline using learned resampling methods. However, training such systems end-to-end remains challenging due to the non-differentiable nature of standard video codecs, which obstructs gradient-based optimization. Recent works have addressed this issue using differentiable proxy models, based either on deep neural networks or hybrid coding schemes with differentiable components such as soft quantization, to approximate the codec behavior. While differentiable proxy codecs have enabled progress in compression-aware learning, they remain approximations that may not fully capture the behavior of standard, non-differentiable codecs. In this work, we introduce a novel framework that enables end-to-end training with real, non-differentiable codecs by leveraging data-driven surrogate gradients derived from actual compression errors. It facilitates the alignment between training objectives and deployment performance. Experimental results show a <strong>5.19% improvement in BD-BR (PSNR)</strong> compared to codec-agnostic training approaches, consistently across the entire rate-distortion convex hull spanning multiple downsampling ratios.
</div>
</div>

<!-- ════════════ OVERVIEW ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Overview</div>
<p>In ABR streaming, high-resolution video is downscaled server-side, encoded with a standard codec (e.g. H.264), transmitted, decoded, and upscaled client-side - typically with a fixed bicubic filter. SCALED optimizes the <strong>learned downscaler</strong> \(f\) so that the full chain - downscale → encode → decode → bicubic upscale - produces the best possible reconstruction at a given bitrate. The key difficulty is that the codec \(\phi\) is non-differentiable: gradients cannot flow through it during training. SCALED solves this by injecting <strong>surrogate gradients</strong> derived from the actual compression error statistics, enabling true end-to-end optimization without any proxy codec.</p>

<img src="{{ base_path }}/images/scaled_overview.png" alt="SCALED pipeline overview" style="width:100%; border-radius: 20px; margin: 1.2em 0; border: 1px solid var(--card-border);" />
</div>

<!-- ════════════ CONTRIBUTIONS ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Contributions</div>
<div class="sp-grid">
  <div class="sp-card">
    <strong>True-codec training</strong>
    Real H.264/x264 in the forward pass. No learned or handcrafted proxy required.
  </div>
  <div class="sp-card">
    <strong>∂ Surrogate Jacobian</strong>
    Reparameterization of the codec gradient via the std. deviation of true compression noise.
  </div>
  <div class="sp-card">
    <strong>Two training variants</strong>
    SCALED<sub>D</sub> (distortion only) and SCALED<sub>RD</sub> (rate-distortion with differentiable rate proxy).
  </div>
</div>
</div>

<!-- ════════════ METHOD ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Method</div>

<p>The core challenge: applying Straight-Through Estimation (STE) to codecs causes divergence - the compression error fully disconnects from gradient flow, leading to \(|\,f(x;\theta_f)\,|_1 \to \infty\). SCALED reparameterizes the codec output as:</p>

<div class="sp-eq">
$$\hat{y} = y + \mathrm{sg}(\epsilon)\,\frac{\sigma(\epsilon)}{\mathrm{sg}(\sigma(\epsilon))}, \qquad \epsilon = \phi(y) - y$$
<div class="sp-eq-label">Eq. (7) - SCALED forward pass</div>
</div>

<p>Gradient flows exclusively through \(\sigma(\epsilon)\), yielding a dynamically scaled surrogate Jacobian that encodes true codec statistics:</p>

<div class="sp-eq">
$$\frac{\partial \hat{y}}{\partial y}\bigg|_{\text{surrogate}} = \mathbf{I} - \frac{\boldsymbol{\epsilon}\,(\boldsymbol{\epsilon} - \bar{\boldsymbol{\epsilon}})^T}{N\,\sigma^2(\boldsymbol{\epsilon})}$$
<div class="sp-eq-label">Eq. (8) - Surrogate Jacobian</div>
</div>

<p>Unlike STE or proxy-based methods, the gradient adapts dynamically to the current compression error distribution.</p>
</div>

<!-- ════════════ RESULTS ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Results</div>

<div class="sp-results">
  <div class="sp-result sp-result-a">
    <div class="val">−6.11%</div>
    <div class="lbl">BD-BR PSNR · XIPH<br/>SCALED<sub>RD</sub> vs Lanczos</div>
  </div>
  <div class="sp-result sp-result-b">
    <div class="val">−5.07%</div>
    <div class="lbl">BD-BR PSNR · UVG<br/>SCALED<sub>RD</sub> vs Lanczos</div>
  </div>
  <div class="sp-result sp-result-c">
    <div class="val">+5.19%</div>
    <div class="lbl">BD-BR gain<br/>vs codec-agnostic</div>
  </div>
  <div class="sp-result sp-result-d">
    <div class="val">×6</div>
    <div class="lbl">scale ratios<br/>2/3 → 1/5</div>
  </div>
</div>

<div class="sp-table-wrap">
<table class="sp-table">
<thead>
<tr>
  <th>Method</th><th>Strategy</th><th>Codec-aware</th>
  <th>PSNR</th><th>SSIM</th><th>VMAF</th><th>VMAF-NEG</th>
</tr>
</thead>
<tbody>
<tr class="group-header"><td colspan="7">XIPH dataset - BD-BR vs Lanczos (↓ is better)</td></tr>
<tr>
  <td>ProgDownLite<sub>YUV</sub></td><td>D-only, no codec</td><td></td>
  <td>-0.85%</td><td>-1.19%</td><td>-4.71%</td><td>-3.60%</td>
</tr>
<tr>
  <td>ProgDownLite<sub>YUV</sub></td><td>STE</td><td>✓</td>
  <td class="bad">+68.57%</td><td class="bad">+48.34%</td><td class="bad">+11.22%</td><td class="bad">+20.69%</td>
</tr>
<tr>
  <td>ProgDownLite<sub>YUV</sub></td><td>Proxy [Guleryuz et al.]</td><td>✓</td>
  <td>-1.47%</td><td>-1.87%</td><td>-2.58%</td><td>-1.67%</td>
</tr>
<tr class="ours">
  <td><strong>SCALED<sub>D</sub></strong></td><td>D + true codec</td><td>✓</td>
  <td class="good">-4.67%</td><td class="good">-5.21%</td><td class="good">-9.80%</td><td class="good">-7.78%</td>
</tr>
<tr class="ours">
  <td><strong>SCALED<sub>RD</sub></strong></td><td>R-D + true codec</td><td>✓</td>
  <td class="good">-6.11%</td><td class="good">-4.29%</td><td class="good">-8.80%</td><td class="good">-7.59%</td>
</tr>
</tbody>
</table>
</div>
</div>

<!-- ════════════ CITATION ════════════ -->
<div class="sp-section">
<div class="sp-section-title">Citation</div>
<div class="sp-citation">
<button class="sp-copy" onclick="
  navigator.clipboard.writeText(document.getElementById('bibRaw').innerText);
  this.textContent='✓ Copied'; setTimeout(()=>this.textContent='Copy',1800);
">Copy</button>
<pre class="sp-bib" id="bibRaw"><span class="bib-type">@INPROCEEDINGS</span>{<span class="bib-key">11417641</span>,
  <span class="bib-field">author</span>    = {<span class="bib-val">Pesnel, Esteban and Le Tanou, Julien and Ropert, Michael
               and Maugey, Thomas and Roumy, Aline</span>},
  <span class="bib-field">booktitle</span> = {<span class="bib-val">2025 Picture Coding Symposium (PCS)</span>},
  <span class="bib-field">title</span>     = {<span class="bib-val">SCALED: Surrogate-gradient for Codec-Aware Learning
               of Downsampling in ABR Streaming</span>},
  <span class="bib-field">year</span>      = {<span class="bib-val">2025</span>},
  <span class="bib-field">pages</span>     = {<span class="bib-val">1--5</span>},
  <span class="bib-field">doi</span>       = {<span class="bib-val">10.1109/PCS65673.2025.11417641</span>}
}</pre>
</div>
</div>

<div class="sp-publisher">
  <span>Published by</span>
  <img src="{{ base_path }}/images/logos/ieee-sps.png" alt="IEEE Signal Processing Society" />
</div>

</div><!-- end .sp -->
