---
layout: chapter
nav_order: 2
parent: "Oslofjord and Glomma River"
title: "Setting up the workflow in Galaxy"
---
# Setting up the workflow in Galaxy

<p class="chapter-meta">Chapter 2 of 4</p>

<div class="chapter-intro">
    <p>Simon Ozkan (NIVA) walks through the <a href="../../reference/glossary#d2kp">data-to-knowledge package</a> "Land-sea interactions: linking river and coastal monitoring data". You will see where to find it on the AquaINFRA platform, how to open the workflow in <a href="../../reference/glossary#aqua-galaxy">Aqua Galaxy</a>, where to download the FerryBox, river and water-body files, how to upload them, and what each step of the workflow does.</p>
</div>

<div class="video-container">
    <iframe src="https://www.youtube.com/embed/llwuimNgXnI" title="Setting up the land-sea workflow in AquaINFRA Galaxy" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

## Data and tools

- **AquaINFRA Galaxy**, where the workflow runs: [aqua.usegalaxy.eu](https://aqua.usegalaxy.eu)
- **FerryBox data**, MS Color Fantasy, on [Zenodo](https://zenodo.org/records/22871644)
- **River logger data**, Glomma at Baterød, on [Zenodo](https://zenodo.org/records/22872799)

## Workflow structure

<figure class="diagram">
    <a href="../../assets/images/oslofjord/image37.png">
        <img src="../../assets/images/oslofjord/image37.png" alt="Workflow diagram with four stages: input data (FerryBox and river data URLs, region and water-body polygons), data pre-processing (extraction and joining by time), data analysis (daily means and aggregation across water bodies or transect) and visualisation (tile plot, scatter plot and map of the assessment area)">
    </a>
    <figcaption>Figure 1: The land-sea interaction workflow, from the FerryBox and river data through extraction, joining and aggregation to the tile plot, the scatter plots and the map of the assessment area.</figcaption>
</figure>

---
