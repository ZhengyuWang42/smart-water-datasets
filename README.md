# Smart Water Datasets

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![Catalog](https://img.shields.io/badge/catalog-63%20entries-blue)

**Language**: **English** | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

[CSV](data/datasets.csv) | [JSON](data/datasets.json) | [Contributing](CONTRIBUTING.md)

A curated list of publicly discoverable data resources for smart water utilities, urban water systems, industrial water treatment, and water AI. This repository indexes resources rather than mirroring third-party data.

**Initial release: 2026-12-16 · 63 resources · 13 categories.**

> Publicly accessible does not mean openly licensed. Provenance, access and licensing are independent. `check upstream` means license not confirmed. Sources were reviewed via web discovery; individual files were not downloaded or validated.

## Contents

- [Hydraulic network models and simulation (5)](#network)
- [Leakage, pressure and burst detection (6)](#leak)
- [Acoustic and vibration leakage detection (3)](#acoustic)
- [Water demand and smart metering (9)](#demand)
- [Pumps, energy and condition monitoring (4)](#pump)
- [Drinking water quality and chlorination (5)](#quality)
- [Drinking water treatment plants (3)](#treatment)
- [Industrial control security and anomaly detection (3)](#cyber)
- [Sewer inspection and computer vision (3)](#sewer)
- [Urban drainage and stormwater (5)](#drainage)
- [Wastewater treatment (6)](#wastewater)
- [GIS and asset management (4)](#asset)
- [Source water, environment and regulation (7)](#context)
- [Related catalogs and reviews](#related)
- [Task-based quick start](#quick-start)

## Legend

- Provenance: field / experimental / synthetic / model / mixed / derived / administrative / unspecified.
- Access: public entry (may require following a paper or code link), portal, request/terms-controlled.
- Primary links point to deposits, official providers or articles; related links may be papers, code or supplementary data.

<a id="network"></a>
## Hydraulic network models and simulation

- [EPANET Benchmarks](https://github.com/KIOS-Research/EPANET-Benchmarks) — Collection of EPANET network models for hydraulics and optimization. `model` `public`
- [Water Distribution System Research Database](https://uknowledge.uky.edu/wdsrd/) — ASCE-supported collection of network models and system descriptions. `model` `public`
- [DiTEC-WDN](https://www.nature.com/articles/s41597-025-06026-0) — Hydraulically simulated states across 36 public networks; article provides data availability and the auxiliary link is code. `synthetic` `public` · [Related](https://zenodo.org/records/17712604)
- [WDN network operation state snapshots](https://zenodo.org/records/10458197) — Simulated configurations across five WDNs including demand, pump speed and tank level variation. `synthetic` `public`
- [Large-Scale Multipurpose WDN Benchmark Datasets](https://zenodo.org/records/11353195) — Simulated hydraulic benchmark data for multiple network topologies. `synthetic` `public` · [Related](https://www.mdpi.com/2673-4591/69/1/50)

<a id="leak"></a>
## Leakage, pressure and burst detection

- [BattLeDIM / L-Town](https://zenodo.org/records/4017659) — Two years of simulated 5-minute SCADA, network INP and leak information; historical and evaluation periods are provided. `synthetic` `public` · [Related](https://battledim.ucy.ac.cy/?page_id=33)
- [LeakDB](https://zenodo.org/records/13985057) — Net1 and Hanoi with 1,000 scenarios each; generator and scoring available. `synthetic` `public` · [Related](https://github.com/KIOS-Research/LeakDB)
- [Generated datasets for burst detection](https://github.com/ArieleZanfei/generated-datasets-for-burst-detection-in-water-distribution-systems) — Generated flow and nodal pressure data for pipe burst studies. `synthetic` `public`
- [Padua pressure monitoring](https://zenodo.org/records/10185234) — Pressure measurements for frequency-domain analysis of an operational network. `field` `public`
- [Multisource WDN anomaly dataset](https://doi.org/10.5281/zenodo.15096167) — 8,737 hourly records derived from real utility data: 18 anomaly-score features and leak-proximity label, not raw SCADA. `derived` `public` · [Related](https://www.nature.com/articles/s41597-026-07203-5)
- [WDSEventDB](https://zenodo.org/records/17547955) — Sensor-equipped physical testbed records including leaks and sensor failures. `experimental` `public`

<a id="acoustic"></a>
## Acoustic and vibration leakage detection

- [Acoustic Based Data Acquisition for Leak Detection](https://data.mendeley.com/datasets/hkn8mxcjyz/1) — Acoustic signals recorded from buried operational water networks in Hong Kong. `field` `public`
- [Self-supervised acoustic leakage detection data](https://zenodo.org/records/18631450) — 1,000 acoustic records mostly from an outdoor training base, plus 114 environmental noise clips. `experimental` `public`
- [Leak Simulations in Experimental Testbed WDS](https://data.mendeley.com/datasets/tbrnp6vrnj/1) — 280 controlled measurements; accelerometer, hydrophone and dynamic pressure, with multiple leak and background conditions. `experimental` `public` · [Related](https://doi.org/10.1016/j.dib.2023.109148)

<a id="demand"></a>
## Water demand and smart metering

- [Battle of Water Demand Forecasting (BWDF)](https://github.com/WaterFutures/wf4bwdf) — Competition DMA inflows, weather and calendar information accessible through the toolkit. `field` `public` · [Related](https://zenodo.org/records/17185809)
- [Cross-Country Water Demand Forecasting](https://zenodo.org/records/21997262) — Replication package for 261 real demand series across Austria, Italy and California. `field` `public`
- [Hourly Water Demand of a Mixed District](https://zenodo.org/records/11045013) — Hourly supplier measurements from January 2016 to March 2021. `field` `public`
- [Water demand datasets](https://data.mendeley.com/datasets/4yhprsgjrf/1) — Includes hourly production and storage inflow/outflow in Hillsborough County. `field` `public`
- [SOWEKI Water Demand Dataset](https://zenodo.org/records/19627517) — Real reservoir outflow records serving small rural areas with realistic data-quality issues. `field` `public`
- [Smart Meter Water Consumption Measurements](https://zenodo.org/records/7506076) — Smart-meter household consumption; additional evaluation data linked separately. `field` `public` · [Related](https://zenodo.org/records/7585347)
- [WEUSEDTO](https://zenodo.org/records/4651443) — Open water end-use consumption dataset and analytics toolkit; deposit includes software. `field` `public` · [Related](https://www.sciencedirect.com/science/article/pii/S2352711022001327)
- [Residential Household Occupancy, Water and Electricity](https://zenodo.org/records/15180141) — Hourly occupancy and water use for eight residential buildings over 122 days. `field` `public`
- [Naples smart-meter morning water use](https://zenodo.org/records/17898148) — Morning-hour water volumes for 1,048 meters in 2016; not full-day series. `field` `public` · [Related](https://doi.org/10.1029/2025WR043200)

<a id="pump"></a>
## Pumps, energy and condition monitoring

- [Water Pump Dataset for a Water Supply System](https://zenodo.org/records/13808085) — Water pump dataset; inspect record and metadata for variables and operating provenance. `unspecified` `public`
- [Centrifugal Pump Dataset](https://zenodo.org/records/15301820) — Eight pump-day CSV files from pumps supplying demineralized water to heating plant boilers; not municipal secondary supply. `field` `public`
- [Centrifugal Pump Multi-Fault Vibration Dataset](https://data.mendeley.com/datasets/63gjxpn7s6/2) — Pump vibration fault data for imbalanced classification and maintenance research. `experimental` `public`
- [Motor Current and Vibration Monitoring for Centrifugal Pump Faults](https://research.utwente.nl/en/datasets/motor-current-and-vibration-monitoring-dataset-for-various-faults/) — Experimental current, voltage and vibration under faults including cavitation and misalignment; limited repetitions. `experimental` `public` · [Related](https://pmc.ncbi.nlm.nih.gov/articles/PMC10751838/)

<a id="quality"></a>
## Drinking water quality and chlorination

- [GECCO Water Quality 2017](https://zenodo.org/records/3884465) — Water and environmental time series for anomaly detection. `unspecified` `public`
- [GECCO Water Quality 2018](https://zenodo.org/records/3884398) — Online drinking water quality anomaly detection competition. `unspecified` `public`
- [GECCO Water Quality 2019](https://zenodo.org/records/4304080) — Online water-quality event detection competition dataset. `unspecified` `public`
- [NYC Distribution Water Quality](https://data.cityofnewyork.us/d/bkwf-xfky) — Municipal distribution-system water quality monitoring, including disinfectant residual and turbidity. `field` `portal`
- [AI for Drinking Water Chlorination Challenge](https://github.com/WaterFutures/AI-for-Drinking-Water-Chlorination-Challenge-IJCAI-25) — EPANET-based control benchmark for distribution-system chlorination; not plant dosing observations. `synthetic` `public` · [Related](https://zenodo.org/records/20152491)

<a id="treatment"></a>
## Drinking water treatment plants

- [Sustainable coagulant optimization dataset](https://data.mendeley.com/datasets/bjcs3rsfph/1) — 1,705 daily plant records including turbidity, temperature, pH and coagulant dosage. `field` `public`
- [Baghdad drinking water treatment dataset](https://zenodo.org/records/22817262) — Operational and water-quality data with jar-test and dosing reference tables; inspect field versus reference tables. `field` `public`
- [UK decentralised drinking water treatment trial](https://ckan.publishing.service.gov.uk/dataset/operational-and-water-quality-data-from-a-decentralised-low-maintenance-drinking-water-tre-2020) — 2019–2020 trial: flow, membrane pressure, ORP and chlorine measurements. `experimental` `portal`

<a id="cyber"></a>
## Industrial control security and anomaly detection

- [Secure Water Treatment (SWaT)](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/dataset-characteristics/swat/) — Physical water treatment testbed process and security-event records; request from iTrust. `experimental` `request` · [Related](https://www.sutd.edu.sg/itrust/itrust-labs/datasets)
- [Water Distribution (WaDi)](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/dataset-characteristics/wadi/) — Physical distribution testbed with sensor and actuator signals; request from iTrust. `experimental` `request` · [Related](https://www.sutd.edu.sg/itrust/itrust-labs/datasets)
- [BATADAL](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/summary-of-available-datasets/) — Simulated water network cybersecurity benchmark; use provider access terms. `synthetic` `request`

<a id="sewer"></a>
## Sewer inspection and computer vision

- [Sewer-ML](https://vap.aau.dk/sewer-ml/) — 1.3 million images from Danish utility inspections; follow the project access and use conditions. `field` `request` · [Related](https://vbn.aau.dk/en/datasets/sewer-ml/)
- [VideoPipe QV-Pipe](https://videopipe.github.io/qvpipe/index.html) — Approximately 9,600 clips, normal plus 16 defect classes; follow project access rules. `field` `request`
- [VideoPipe CCTV-Pipe](https://videopipe.github.io/cctvpipe/index.html) — Untrimmed inspection videos for temporal localization of defects. `field` `request`

<a id="drainage"></a>
## Urban drainage and stormwater

- [Bellinge urban drainage dataset](https://doi.org/10.11583/DTU.c.5029124) — 2010–2020 rainfall, in-sewer flow and water levels plus SWMM and MIKE URBAN models; data links in article. `mixed` `public` · [Related](https://essd.copernicus.org/articles/13/4779/2021/)
- [Continuous sewer hydraulics and pollutant observations](https://zenodo.org/records/15783832) — Three years of hydraulic, rainfall and pollutant observations plus SWMM model. `mixed` `public`
- [Large-scale urban drainage physical facility](https://zenodo.org/records/7941067) — Rainfall simulator, street and sewer test facility measurements. `experimental` `public`
- [Rainfall variability and pressurized drainage flow](https://zenodo.org/records/15690987) — Paper replication scripts and drainage simulation data. `mixed` `public`
- [Sewer Network and Smart Water Meter Data](https://zenodo.org/records/14001028) — Combined resource for modeling water distribution and sewer networks; inspect documentation for provenance. `unspecified` `public`

<a id="wastewater"></a>
## Wastewater treatment

- [UCI Water Treatment Plant](https://doi.org/10.24432/C5FS4C) — Daily urban wastewater treatment sensor measurements, not a drinking water plant. `field` `public` · [Related](https://archive-beta.ics.uci.edu/dataset/106/water%2Btreatment%2Bplant)
- [WWTP Nutrient Removal System](https://data.mendeley.com/datasets/34rpmsxc4z/1) — Agtrup plant process, control and environmental data at 2-minute sampling. `field` `public`
- [Time Series Dataset for Modeling and Forecasting N2O](https://doi.org/10.17632/xmbxhscgpr.4) — Two years of full-scale N2O measurements sampled every two minutes. `field` `public` · [Related](https://vbn.aau.dk/en/datasets/time-series-dataset-for-modeling-and-forecasting-of-n2o-in-wastew/)
- [Full Scale Wastewater Treatment Plant Data](https://data.mendeley.com/datasets/pprkvz3vbd/1) — Combined Melbourne Water and airport weather records. `field` `public`
- [BSM1/ASM surrogate benchmark](https://data.mendeley.com/datasets/g3wrt23w43/2) — 100 sets of process and effluent simulations for surrogate model evaluation. `synthetic` `public`
- [Co-UDlabs LPICM wastewater monitoring](https://zenodo.org/records/15285089) — High-frequency conductivity and ammonium measurements at a CSO tank and WWTP inlet. `field` `public`

<a id="asset"></a>
## GIS and asset management

- [Kitchener Water Mains](https://open-kitchenergis.opendata.arcgis.com/datasets/water-mains/explore) — Municipal water main inventory; join with failure records only after verifying identifiers. `field` `portal` · [Related](https://doi.org/10.1080/09617353.2024.2369961)
- [Kitchener Water Main Breaks](https://open-kitchenergis.opendata.arcgis.com/datasets/water-main-breaks/explore) — Municipal water main break records for failure modeling. `field` `portal` · [Related](https://www.mdpi.com/2673-4591/69/1/13)
- [Toronto Watermain Breaks](https://data.urbandatacentre.ca/en/catalogue/city-toronto-watermain-breaks) — Municipal break history catalog; follow source link for underlying files. `field` `portal`
- [Learning Limitations pipe condition dataset](https://zenodo.org/records/21875973) — Anonymized condition assessment dataset and research resources. `field` `public`

<a id="context"></a>
## Source water, environment and regulation

- [China water quality 1980–2022](https://essd.copernicus.org/articles/16/1137/2024/essd-16-1137-2024-assets.html) — 18 indicators at 2,384 monitoring sites across inland and coastal waters; data links on assets page. `field` `public`
- [UNEP GEMS/Water Global Freshwater Quality Archive](https://zenodo.org/records/18459694) — Open subset of GEMStat global freshwater quality data. `field` `public` · [Related](https://gemstat.org/data-gemstat/data-portal/)
- [US Water Quality Portal](https://waterqualitydata.epa.gov/) — Multi-agency discrete water-quality observations. `field` `portal`
- [USGS Water Data for the Nation](https://waterdata.usgs.gov/) — Stream, groundwater and other water observations; API available. `field` `portal` · [Related](https://api.waterdata.usgs.gov/)
- [EPA SDWIS / ECHO](https://echo.epa.gov/tools/data-downloads) — Public water systems, violations and regulatory records; not plant SCADA. `administrative` `portal` · [Related](https://echo.epa.gov/tools/data-downloads/sdwis-download-summary)
- [China monthly sectoral water use](https://www.nature.com/articles/s41597-025-05400-2) — Monthly sectoral withdrawals at 0.1-degree resolution, 1965–2022; article links to data. `derived` `public`
- [China sectoral water pollution discharges](https://www.nature.com/articles/s41597-026-06595-8) — Annual gridded COD and ammonia nitrogen discharges across five sectors, 2007–2022. `derived` `public`

<a id="related"></a>
## Related catalogs and reviews

- [WaterBenchmarkHub](https://waterfutures.github.io/WaterBenchmarkHub/) — Benchmark catalog and Python loaders for WDNs.
- [Water demand dataset review](https://zenodo.org/records/4390460) — Metadata review of 92 demand datasets; not 92 confirmed downloadable datasets.
- [WDDreview GitHub](https://github.com/AnnaDiMauro/WDDreview) — Companion spreadsheet and review.
- [WaterBenchmarkHub GitHub](https://github.com/WaterFutures/WaterBenchmarkHub) — Benchmark implementation and documentation.
- [Awesome Public Datasets](https://github.com/awesomedata/awesome-public-datasets) — Inspiration and cross-domain catalog.

<a id="quick-start"></a>
## Task-based quick start

| Task | Suggested starting points |
|---|---|
| acoustic leak detection | [Acoustic Based Data Acquisition for Leak Detection](https://data.mendeley.com/datasets/hkn8mxcjyz/1), [Self-supervised acoustic leakage detection data](https://zenodo.org/records/18631450), [Leak Simulations in Experimental Testbed WDS](https://data.mendeley.com/datasets/tbrnp6vrnj/1) |
| pressure / DMA leakage | [BattLeDIM / L-Town](https://zenodo.org/records/4017659), [LeakDB](https://zenodo.org/records/13985057), [Padua pressure monitoring](https://zenodo.org/records/10185234), [WDSEventDB](https://zenodo.org/records/17547955) |
| demand forecasting | [Battle of Water Demand Forecasting (BWDF)](https://github.com/WaterFutures/wf4bwdf), [Cross-Country Water Demand Forecasting](https://zenodo.org/records/21997262), [Hourly Water Demand of a Mixed District](https://zenodo.org/records/11045013) |
| pump condition monitoring | [Water Pump Dataset for a Water Supply System](https://zenodo.org/records/13808085), [Motor Current and Vibration Monitoring for Centrifugal Pump Faults](https://research.utwente.nl/en/datasets/motor-current-and-vibration-monitoring-dataset-for-various-faults/), [Centrifugal Pump Multi-Fault Vibration Dataset](https://data.mendeley.com/datasets/63gjxpn7s6/2) |
| plant dosing and water quality | [Sustainable coagulant optimization dataset](https://data.mendeley.com/datasets/bjcs3rsfph/1), [Baghdad drinking water treatment dataset](https://zenodo.org/records/22817262), [GECCO Water Quality 2019](https://zenodo.org/records/4304080), [NYC Distribution Water Quality](https://data.cityofnewyork.us/d/bkwf-xfky) |
| hydraulic surrogate / digital twin | [DiTEC-WDN](https://www.nature.com/articles/s41597-025-06026-0), [Large-Scale Multipurpose WDN Benchmark Datasets](https://zenodo.org/records/11353195), [EPANET Benchmarks](https://github.com/KIOS-Research/EPANET-Benchmarks) |
| sewer inspection and drainage | [Sewer-ML](https://vap.aau.dk/sewer-ml/), [VideoPipe QV-Pipe](https://videopipe.github.io/qvpipe/index.html), [Bellinge urban drainage dataset](https://doi.org/10.11583/DTU.c.5029124) |

## Usage and contribution

Follow upstream data licenses and citation requirements. Use chronological or site/network-grouped splits to avoid overlapping windows and event leakage. Simulation performance does not establish field performance.

Contributions, corrections, and broken-link reports are welcome through issues or pull requests. See [CONTRIBUTING.md](CONTRIBUTING.md).

**License:** [Catalog-only terms](LICENSE.md). Third-party data retain their original terms.
