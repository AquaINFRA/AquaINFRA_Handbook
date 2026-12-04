---
layout: chapter
nav_order: 3
parent: "Tordera River Basin & Malta"
title: "MITgcm in Galaxy: the marine model"
---
# MITgcm in Galaxy: the marine model

<p class="chapter-meta">Chapter 3 of 4</p>

<div class="chapter-intro">
    <p>Savitri Galiana (ICM-CSIC) presents the marine modelling system built on <a href="../../reference/glossary#mitgcm">MITgcm</a>. It runs in the AquaINFRA VRE without scripts, installation or computing resources of your own, predicts temperature, salinity and currents in three dimensions, and takes the river model's output as its input.</p>
</div>

<div class="video-container">
    <iframe src="https://www.youtube.com/embed/NCNCilxvpfE" title="MITgcm in Galaxy: the marine modelling system" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

## Workflow structure

<figure class="diagram">
    <a href="../../assets/images/tordera-malta/image42.png">
        <img src="../../assets/images/tordera-malta/image42.png" alt="The AquaINFRA Marine Modeling System workflow in Aqua Galaxy, with a preprocessing tool, an MITgcm model run tool and a plotting tool">
    </a>
    <figcaption>Figure 1: The marine modelling workflow in Aqua Galaxy. A preprocessing tool transforms and interpolates the input data (1), the model run tool simulates with MITgcm (2), and a plotting tool maps the results (3).</figcaption>
</figure>

---
