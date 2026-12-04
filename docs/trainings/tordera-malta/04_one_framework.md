---
layout: chapter
nav_order: 4
parent: "Tordera River Basin & Malta"
title: "One framework from river to sea"
---
# One framework from river to sea

<p class="chapter-meta">Chapter 4 of 4</p>

<div class="chapter-intro">
    <p>Nobody is an expert in every domain. Lluís Pesquer (CREAF) shows how AquaINFRA lets freshwater and marine researchers run each other's models, and how the Tordera model was tested on the Vantaanjoki river in Finland. Xavier Garcia (ICM-CSIC) closes the series: the workflows are generic, reusable, and published through AquaINFRA and Galaxy.</p>
</div>

<div class="video-container">
    <iframe src="https://www.youtube.com/embed/t2VtTyYOAH4" title="One framework from river to sea, open for reuse" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>

## Workflow structure

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#eaf1fc','primaryBorderColor':'#3564ac','primaryTextColor':'#070608','lineColor':'#3564ac','fontFamily':'Inter, system-ui, sans-serif','fontSize':'15px'}}}%%
flowchart LR
    A([River model<br/>SWAT+]) --> B([Conversion<br/>SWAT+ to MITgcm])
    B --> C([Marine model<br/>MITgcm])
    C --> D([Maps of temperature,<br/>salinity and currents])
```

## What you can reuse

- **Coupled inland and marine workflow**, which runs the SWAT+ river model and passes its output to the MITgcm marine model in Aqua Galaxy.
- **Marine component**, the MITgcm workflow on its own.
- **Data model, toolbox and workflow**, each published with a DOI in <a href="../../reference/glossary#b2share">B2SHARE</a>.

To see the river side applied to another catchment, follow the [Vantaanjoki and Gulf of Finland](../gulf-of-finland/) use case.

---
