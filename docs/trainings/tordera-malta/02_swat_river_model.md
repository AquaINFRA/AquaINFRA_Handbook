---
layout: chapter
nav_order: 2
parent: "Tordera River Basin & Malta"
title: "SWAT in Galaxy: the river model"
---
# SWAT in Galaxy: the river model

<p class="chapter-meta">Chapter 2 of 4</p>

<div class="chapter-intro">
    <p>Amanda Batlle-Morera (CREAF) explains the <a href="../../reference/glossary#swat">SWAT</a> watershed model and why it now runs in the <a href="../../reference/glossary#vre">AquaINFRA VRE</a>. She then goes through the SWAT workflow in <a href="../../reference/glossary#aqua-galaxy">Aqua Galaxy</a> step by step and plots its result for storm Gloria.</p>
</div>

<div class="video-container">
    <iframe src="https://www.youtube.com/embed/2SE-zGVG-jE" title="SWAT in Galaxy: the river model and its workflow" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

## Workflow structure

<figure class="diagram">
    <a href="../../assets/images/tordera-malta/image41.png">
        <img src="../../assets/images/tordera-malta/image41.png" alt="The Tordera SWAT+ workflow in Aqua Galaxy, from project and parameter inputs through the SWAT+ analysis step to an output file that feeds the MITgcm marine model">
    </a>
    <figcaption>Figure 1: The SWAT+ workflow in Aqua Galaxy. The inland model runs on the Tordera project (1), its output is converted for the marine model (2) and handed on to MITgcm (3).</figcaption>
</figure>

<div class="callout">
    <strong><span class="badge">RESULT</span></strong>
    <p>With more forest cover in the Tordera catchment, the simulated flood peak of storm Gloria is lower.</p>
</div>

---
