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

<style>
/* Hide template auto-generated header */
.page__title, .page__meta, .page__share, .page__footer-follow { display: none !important; }

/* ── Base ── */
.sp { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; color: var(--text); }

/* ── Hero banner ── */
.sp-hero {
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: 12px; padding: 2em 2.2em 1.8em;
  margin-bottom: 2em; color: var(--text); position: relative; overflow: hidden;
}
.sp-hero-logos {
  position: absolute; top: 1.2em; right: 1.5em;
  display: flex; align-items: center; gap: 1em;
  opacity: 0.5; z-index: 1;
}
.sp-hero-logos img {
  height: 20px; width: auto; object-fit: contain;
  opacity: 0.5;
}
.sp-hero-logos img[alt="MediaKind"] {

}
.sp-hero::before {
  content: ''; position: absolute; top: -40px; right: -40px;
  width: 200px; height: 200px; border-radius: 50%;
  background: rgba(var(--accent-rgb),0.06);
}
.sp-hero::after {
  content: ''; position: absolute; bottom: -60px; left: 30%;
  width: 300px; height: 300px; border-radius: 50%;
  background: rgba(var(--accent-rgb),0.04);
}
.sp-hero-venue {
  display: inline-flex; align-items: center; gap: 0.4em;
  background: var(--accent-subtle); border: 1px solid var(--pill-border);
  border-radius: 20px; padding: 0.25em 0.9em;
  font-size: 0.8em; font-weight: 500; margin-bottom: 1em; color: var(--accent);
}
.sp-hero-title {
  font-size: 1.5em; font-weight: 800; line-height: 1.3;
  margin: 0 0 0.8em 0; max-width: 700px; color: var(--heading);
}
.sp-hero-title em { color: var(--accent); font-style: normal; }
.sp-authors {
  font-size: 0.88em; margin-bottom: 0.5em; opacity: 0.9; line-height: 1.8; color: var(--text);
}
.sp-authors .me { font-weight: 700; color: var(--accent); }
.sp-affiliations {
  font-size: 0.75em; opacity: 0.65; margin-bottom: 1.4em; line-height: 1.7; color: var(--text-secondary);
}
.sp-buttons { display: flex; flex-wrap: wrap; gap: 0.5em; }
.sp-btn {
  display: inline-flex; align-items: center; gap: 0.35em;
  padding: 0.45em 1.1em; border-radius: 6px;
  font-size: 0.82em; font-weight: 600;
  text-decoration: none !important; cursor: pointer; border: none;
  transition: transform 0.15s, box-shadow 0.15s;
}
.sp-btn:hover { transform: none; box-shadow: none; }
.sp-btn-primary { background: rgba(var(--accent-rgb),0.2); color: var(--accent); border: 1px solid var(--pill-border); }
.sp-btn-secondary { background: var(--accent-subtle); color: var(--accent); border: 1px solid var(--pill-border); }
.sp-btn-secondary:hover { background: var(--accent); color: white; }

/* ── Tags ── */
.sp-tags { margin: 0 0 0.8em 0; }
.sp-tag {
  display: inline-block; padding: 0.2em 0.7em; border-radius: 20px;
  font-size: 0.76em; font-weight: 500; margin: 2px;
  background: var(--accent-warm-subtle); color: var(--accent-warm);
  border: 1px solid rgba(var(--accent-rgb),0.15);
}

/* ── Sections ── */
.sp-section { margin: 2em 0 0.6em; }
.sp-section-title {
  font-size: 1.05em; font-weight: 700; color: var(--heading);
  
  margin: 0 0 0.8em 0;
}
.sp-abstract {
  background: var(--card-bg); border: 1px solid var(--card-border);
  border-radius: 8px; padding: 1.1em 1.3em;
  font-size: 0.92em; line-height: 1.8; color: var(--text);
}

/* ── Contribution grid ── */
.sp-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px,1fr)); gap: 0.8em; }
.sp-card {
  background: var(--card-bg); border: 1px solid var(--card-border);
  border-radius: 8px; padding: 0.9em 1em;
  font-size: 0.87em; line-height: 1.55; color: var(--text);
  border-top: 3px solid var(--blue);
}
.sp-card strong { display: block; color: var(--heading); margin-bottom: 0.3em; font-size: 0.95em; }

/* ── Result cards ── */
.sp-results { display: flex; flex-wrap: wrap; gap: 0.8em; margin: 0.8em 0 1.4em; }
.sp-result {
  border-radius: 10px; padding: 1em 1.4em; text-align: center;
  min-width: 120px; flex: 1;
}
.sp-result-a { background: var(--accent-subtle); color: var(--accent); }
.sp-result-b { background: var(--accent-subtle); color: var(--accent); }
.sp-result-c { background: var(--accent-subtle); color: var(--accent); }
.sp-result-d { background: var(--accent-subtle); color: var(--accent); }
.sp-result .val { font-size: 1.5em; font-weight: 800; }
.sp-result .lbl { font-size: 0.7em; opacity: 0.88; margin-top: 0.3em; line-height: 1.4; }

/* ── Citation ── */
.sp-citation {
  position: relative; background: #1a202c; color: #a0aec0;
  border-radius: 10px; padding: 1.3em 1.5em 1em;
  font-family: 'SFMono-Regular', Consolas, monospace;
  font-size: 0.81em; line-height: 1.75; overflow-x: auto; margin-top: 0.8em;
}
.sp-copy {
  position: absolute; top: 0.7em; right: 0.8em;
  background: #2d3748; color: #a0aec0; border: none;
  border-radius: 5px; padding: 0.25em 0.8em;
  font-size: 0.78em; cursor: pointer;
}
.sp-copy:hover { background: #4a5568; color: #fff; }
pre.sp-bib { margin: 0; white-space: pre-wrap; color: #a0aec0; }
.bib-key  { color: #fc8181; }
.bib-val  { color: #68d391; }
.bib-type { color: #b794f4; font-weight: 700; }
.bib-field { color: #63b3ed; }

/* ── Publisher logo ── */
.sp-publisher {
  display: flex; justify-content: flex-end; align-items: center;
  gap: 0.6em; margin-top: 2em; padding-top: 1em;
  border-top: 1px solid var(--separator);
}
.sp-publisher img {
  height: 32px; width: auto; object-fit: contain;
  opacity: 0.35;
  transition: opacity 0.3s;
}
.sp-publisher img:hover { opacity: 0.7; }
.sp-publisher span {
  font-size: 0.7em; color: var(--text-tertiary); font-weight: 500;
}
</style>

<div class="sp">

<!-- ════════════ HERO ════════════ -->
<div class="sp-hero">
  <div class="sp-hero-logos">
    <img src="{{ base_path }}/images/logos/inria.png" alt="INRIA" />
    <img src="{{ base_path }}/images/logos/mediakind.svg" alt="MediaKind" />
  </div>
  <div class="sp-hero-venue">📝 Preprint · Submitted to IEEE Transactions on Image Processing · December 2026</div>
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
    <a class="sp-btn sp-btn-primary" href="{{ base_path }}/files/beyond-upscaler-awareness.pdf" target="_blank">📄 PDF</a>
    <a class="sp-btn sp-btn-secondary" href="{{ base_path }}/files/beyond-upscaler-awareness-supp.pdf" target="_blank">📎 Supplementary</a>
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
    <strong>📐 Codec-free bound</strong>
    The pseudoinverse of the upscaler is MSE-optimal among all downscalers, nonlinear ones included: codec-agnostic training can at best rediscover it.
  </div>
  <div class="sp-card">
    <strong>🔍 Effective-filter analysis</strong>
    Codec-aware filters depart from the pseudoinverse in a structured way: lower cutoff at higher QP, with x264 more than VVenC, and in flat regions more than on edges.
  </div>
  <div class="sp-card">
    <strong>📊 Multi-encoder benchmark</strong>
    Rate-distortion results with x264, x265 and VVenC, five metrics and convex hulls over four scale factors, linked to how far the filters move.
  </div>
</div>
<p>This work extends our conference papers on <a href="/publication/scaled">SCALED</a> and <a href="/publication/loresnet">LoResNet</a>.</p>
</div>

</div><!-- end .sp -->
