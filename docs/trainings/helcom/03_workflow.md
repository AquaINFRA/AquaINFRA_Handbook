---
layout: chapter
nav_order: 3
parent: "HELCOM Baltic Sea"
title: "Workflow"
---
# Workflow

<p class="chapter-meta">Chapter 3 of 4</p>

**Video, Part 5:** From nutrient data to status: the HELCOM workflows

<div class="video-container">
    <iframe src="https://www.youtube.com/embed/xkJecPAexHg" title="From nutrient data to status: the HELCOM workflows" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

<div class="chapter-intro">
    <p>A breakdown of the analytical pipelines and data integration steps used to assess the effectiveness of measures in the Baltic Sea.</p>
</div>

The workflow focuses on standardizing diverse environmental and anthropogenic datasets to create a unified view of the Baltic Sea's health.

### Workflow Stages

1. **Pollution Load Compilation (PLC):** 
   - Automates the ingestion of nutrient emission data.
   - Calculates riverine and direct point-source nutrient loads entering the Baltic Sea.
   - Generates load trends to assess if targets set by the Baltic Sea Action Plan (BSAP) are being met.

2. **DAPSIM Integration:**
   - Connects spatial data representing **Activities** (e.g., shipping, agriculture) with calculated **Pressures** (nutrient loads).
   - Links these pressures to the observed **State** (water quality metrics).
   - Evaluates the **Impacts** on biodiversity and cross-references them against implemented **Measures** (policy changes).

3. **Data Harmonisation & Visualisation:**
   - Harmonises qualitative datasets, ensuring descriptive measures can be mapped spatially.
   - Exports the combined DAPSIM results as interactive dashboards and maps, allowing policy-makers to pinpoint regional successes and failures.

> [!TIP]
> This workflow acts as a reproducible template that can be run periodically to generate the official HELCOM thematic assessments.

### Data Flows & Implementation

The implementation process relies on established data flows and systematic workflows. The HELCOM Pollution Load Compilation (PLC) forms the foundation of this process.

<figure class="diagram">
      <img src="../../assets/images/helcom/image25.png" alt="Generalized data flows in HELCOM pollution load compilation process" >
      <figcaption>Figure 1: Generalized data flows in the HELCOM pollution load compilation process.</figcaption>
    </figure>

To assess the eutrophication state, the **HEAT** (HELCOM Eutrophication Assessment Tool) workflow has been modeled and published in the AquaINFRA Galaxy platform.

<div class="figure-pair">
    <figure class="diagram">
      <img src="../../assets/images/helcom/image26.png" alt="HELCOM eutrophication assessment tool workflow" >
      <figcaption>Figure 2a: Conceptual HELCOM eutrophication assessment tool workflow.</figcaption>
    </figure>
    <figure class="diagram">
      <img src="../../assets/images/helcom/image27.png" alt="HELCOM eutrophication assessment tool workflow in Galaxy platform" >
      <figcaption>Figure 2b: Tool workflow implemented in the Galaxy platform.</figcaption>
    </figure>
</div>

<figure class="diagram">
      <img src="../../assets/images/helcom/image28.png" alt="Visualization of final outputs of the eutrophication assessment tool workflow applied for the Baltic Sea" >
      <figcaption>Figure 3: Visualization of final outputs of the eutrophication assessment tool applied for the Baltic Sea.</figcaption>
    </figure>

---
