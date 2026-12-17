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

<div class="strip-wrapper">
<div class="strip-content cv-simple">
<h1 class="strip-title">Resume</h1>

<p class="cv-lead">PhD in video compression &amp; deep learning &middot; PhD intern at Disney Research|Studios, Zurich<br/>
<a href="{{ base_path }}/files/Esteban_Pesnel_CV.pdf" target="_blank">Download CV (PDF)</a></p>

<h2>Education</h2>

<div class="cv-row"><div class="cv-when">2023 – Dec 2026</div><div>
  <strong>Ph.D.</strong>, Université de Rennes / INRIA (team CompACT) &amp; MediaKind (CIFRE), Rennes. Obtained December 2, 2026.<br/>
  <em>Learned video downscaling for end-to-end Rate-Distortion optimization of video streaming systems.</em>
  <div class="cv-note">Surrogate gradients for end-to-end training through non-differentiable codecs (H.264, VVC), with up to −23.59% BD-Rate gains.</div>
</div></div>

<div class="cv-row"><div class="cv-when">Sep 2022 – Jan 2023</div><div>
  <strong>Exchange semester</strong>, Aerospace &amp; Aeronautical Engineering, ÉTS Montréal, Canada.
  <div class="cv-note">Fly-by-wire systems, video communication systems, DSP architecture, introduction to avionics.</div>
</div></div>

<div class="cv-row"><div class="cv-when">2020 – 2023</div><div>
  <strong>M.Ing.</strong>, Electronic &amp; Computer Engineering, INSA Rennes.
  <div class="cv-note">Embedded systems, signal processing, image analysis, AI (CNN, transfer learning, GANs), VHDL, real-time systems.</div>
</div></div>

<div class="cv-row"><div class="cv-when">2018 – 2020</div><div>
  <strong>CUPGE</strong>, Computer Science &amp; Engineering, ESIR, Rennes.
  <div class="cv-note">Preparatory cycle, ranked 4th / 45.</div>
</div></div>

<h2>Experience</h2>

<div class="cv-row"><div class="cv-when">Nov 2026 – Feb 2027</div><div>
  <strong>PhD Intern</strong>, Disney Research|Studios, Zurich, Switzerland.
  <div class="cv-note">Deep-learning-based video processing in the context of AOM (AV2).</div>
</div></div>

<div class="cv-row"><div class="cv-when">2023 – 2026</div><div>
  <strong>PhD Researcher</strong>, MediaKind &amp; INRIA CompACT, Rennes (CIFRE).
  <div class="cv-note">Codec-aware neural pre- and post-processing for ABR streaming; surrogate gradients through standard codecs.</div>
</div></div>

<div class="cv-row"><div class="cv-when">Jan – Jul 2023</div><div>
  <strong>Video Codec Research Intern</strong>, MediaKind, Cesson-Sévigné, France.
  <div class="cv-note">Fast VVC/HEVC intra/inter partitioning: a prediction model for the optimal split pattern of a coding unit, reducing encoding complexity.</div>
</div></div>

<div class="cv-row"><div class="cv-when">May – Aug 2022</div><div>
  <strong>Video Research Intern</strong>, Haivision, Rennes, France.
  <div class="cv-note">AV1 / VP9 transcoding evaluation (VMAF, PSNR, BD-Rate), a performance analysis tool on GStreamer / libx264, and ML for content-aware H.264 preset prediction.</div>
</div></div>

<div class="cv-row"><div class="cv-when">Jun – Aug 2021</div><div>
  <strong>Video Research Intern</strong>, Harmonic, France.
  <div class="cv-note">Impact of AI-based upscaling followed by downscaling on perceived quality and H.264/H.265 encoding performance.</div>
</div></div>

<h2>Teaching</h2>

<div class="cv-row"><div class="cv-when">Mar 2024 – Jun 2025</div><div>
  <strong>Part-time Lecturer</strong>, Université de Rennes (ESIR, ISTIC, M2 EEEA).
  <div class="cv-note">Video compression basics (ACV), image &amp; entropy coding, AI &amp; data science, Python / C++ programming. Fall 2025: AI tools and coding tools, M2 SIVOS.</div>
</div></div>

<h2>Academic Service</h2>

<div class="cv-row"><div class="cv-when">2027</div><div><strong>Reviewer</strong>, IEEE ICASSP 2027.</div></div>
<div class="cv-row"><div class="cv-when">2026</div><div><strong>Session Chair</strong>, Video Streaming and Delivery, IEEE VCIP 2026, Singapore.</div></div>
<div class="cv-row"><div class="cv-when">2026</div><div><strong>Reviewer</strong>, IEEE ICIP 2026.</div></div>

<h2>Publications</h2>

{% assign pubs_sorted = site.publications | sort: 'date' | reverse %}
{% for post in pubs_sorted %}
<div class="cv-row"><div class="cv-when">{{ post.date | date: "%Y" }}</div><div>
  <a href="{{ post.url | relative_url }}">{{ post.title }}</a>. <em>{{ post.venue }}</em>.
</div></div>
{% endfor %}

<h2>Skills</h2>

<div class="cv-row"><div class="cv-when">Programming</div><div>Python, C / C++, PyTorch / TensorFlow, VHDL</div></div>
<div class="cv-row"><div class="cv-when">Video</div><div>H.264 / AVC, H.265 / HEVC, H.266 / VVC, AV1 / VP9, ABR streaming, bitrate ladder</div></div>
<div class="cv-row"><div class="cv-when">ML</div><div>Deep learning, CNN / U-Net, differentiable programming, surrogate gradients</div></div>
<div class="cv-row"><div class="cv-when">Languages</div><div>French (native), English (TOEIC 935 / 990), Spanish (professional)</div></div>

</div>
</div>
