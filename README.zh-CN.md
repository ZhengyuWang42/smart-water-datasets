# Smart Water Datasets · 智慧水务开放数据集

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![Catalog](https://img.shields.io/badge/catalog-63%20entries-blue)

**Language**: [English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

[CSV](data/datasets.csv) | [JSON](data/datasets.json) | [贡献指南](CONTRIBUTING.md)

面向智慧水务、城市供排水、工业水处理和水务 AI 的精选公开数据资源目录。仅索引数据，不镜像第三方数据。

**初版：2026-12-16｜63 条资源｜13 个分类。**

> 公开可访问不等于开放许可。数据来源、访问方式和许可分别标注；`check upstream` 表示许可未核实。入口经网页检索核对，不代表已下载或验证所有文件。

## 分类目录

- [管网水力模型与仿真 (5)](#network)
- [漏损、压力与爆管检测 (6)](#leak)
- [声学与振动漏损检测 (3)](#acoustic)
- [需水预测与智能水表 (9)](#demand)
- [泵组、能耗与设备诊断 (4)](#pump)
- [饮用水水质与加氯 (5)](#quality)
- [净水厂运行与工艺优化 (3)](#treatment)
- [工控安全与异常检测 (3)](#cyber)
- [排水管道巡检与视觉识别 (3)](#sewer)
- [城市排水与雨洪 (5)](#drainage)
- [污水处理 (6)](#wastewater)
- [GIS 与资产管理 (4)](#asset)
- [水源、环境与监管背景 (7)](#context)
- [相关资源与综述](#related)
- [按任务快速选数据](#quick-start)

## 标注规则

- 来源：现场实测 / 受控实验 / 仿真 / 模型 / 混合来源 / 衍生数据 / 监管记录 / 来源待核实。
- 访问：公开入口（可能通过论文或代码取得）、官方门户、申请/条款限制。
- 主链接优先原始存档、官方机构或论文；关联链接可能是论文、代码或补充数据。

<a id="network"></a>
## 管网水力模型与仿真

- [EPANET 基准管网 / EPANET Benchmarks](https://github.com/KIOS-Research/EPANET-Benchmarks) — EPANET 管网模型集合，适合水力计算和优化。 `模型` `公开入口`
- [肯塔基大学供水管网研究数据库 / Water Distribution System Research Database](https://uknowledge.uky.edu/wdsrd/) — ASCE 支持的管网模型及系统描述集合。 `模型` `公开入口`
- [大规模水力工况数据 / DiTEC-WDN](https://www.nature.com/articles/s41597-025-06026-0) — 36 个公开管网的水力仿真工况；主链接论文含数据可用性说明，辅助链接为代码。 `仿真` `公开入口` · [关联资料](https://zenodo.org/records/17712604)
- [管网运行状态快照 / WDN network operation state snapshots](https://zenodo.org/records/10458197) — 5 个管网的需求、泵速、水箱液位等配置仿真工况。 `仿真` `公开入口`
- [多用途管网深度学习基准 / Large-Scale Multipurpose WDN Benchmark Datasets](https://zenodo.org/records/11353195) — 面向多种拓扑的水力仿真基准。 `仿真` `公开入口` · [关联资料](https://www.mdpi.com/2673-4591/69/1/50)

<a id="leak"></a>
## 漏损、压力与爆管检测

- [管网漏损检测与定位竞赛 / BattLeDIM / L-Town](https://zenodo.org/records/4017659) — 两年仿真 SCADA（5 分钟）、INP 模型及漏损记录，含历史与评价时段。 `仿真` `公开入口` · [关联资料](https://battledim.ucy.ac.cy/?page_id=33)
- [漏损诊断仿真基准 / LeakDB](https://zenodo.org/records/13985057) — Net1 与 Hanoi 各 1000 个情景，另有生成器和评分工具。 `仿真` `公开入口` · [关联资料](https://github.com/KIOS-Research/LeakDB)
- [爆管检测生成数据 / Generated datasets for burst detection](https://github.com/ArieleZanfei/generated-datasets-for-burst-detection-in-water-distribution-systems) — 用于爆管检测的生成流量、节点压力数据。 `仿真` `公开入口`
- [帕多瓦管网压力监测 / Padua pressure monitoring](https://zenodo.org/records/10185234) — 实际管网压力记录，可开展频域分析。 `现场实测` `公开入口`
- [斯洛伐克多源管网异常数据 / Multisource WDN anomaly dataset](https://doi.org/10.5281/zenodo.15096167) — 基于真实水司数据的8737条小时记录：18个异常分数及漏损邻近标签，并非原始SCADA。 `衍生数据` `公开入口` · [关联资料](https://www.nature.com/articles/s41597-026-07203-5)
- [供水试验台多类异常事件数据 / WDSEventDB](https://zenodo.org/records/17547955) — 带传感器的物理试验台记录，含漏损及传感器故障等事件。 `受控实验` `公开入口`

<a id="acoustic"></a>
## 声学与振动漏损检测

- [香港真实埋地管网声学漏损数据 / Acoustic Based Data Acquisition for Leak Detection](https://data.mendeley.com/datasets/hkn8mxcjyz/1) — 香港实际埋地管网录制的声学信号。 `现场实测` `公开入口`
- [东莞漏损声学数据 / Self-supervised acoustic leakage detection data](https://zenodo.org/records/18631450) — 约 1000 条声学数据主要来自室外训练基地，另有 114 条环境噪声片段。 `受控实验` `公开入口`
- [多传感器漏损实验台数据 / Leak Simulations in Experimental Testbed WDS](https://data.mendeley.com/datasets/tbrnp6vrnj/1) — 280 次受控测量，含加速度、水听器、动态压力以及多种漏损和背景工况。 `受控实验` `公开入口` · [关联资料](https://doi.org/10.1016/j.dib.2023.109148)

<a id="demand"></a>
## 需水预测与智能水表

- [供水需求预测竞赛 / Battle of Water Demand Forecasting (BWDF)](https://github.com/WaterFutures/wf4bwdf) — 通过工具包访问竞赛 DMA 进水、气象及日历信息。 `现场实测` `公开入口` · [关联资料](https://zenodo.org/records/17185809)
- [跨国真实需水预测基准 / Cross-Country Water Demand Forecasting](https://zenodo.org/records/21997262) — 奥地利、意大利、加州 261 条真实需求序列复现包。 `现场实测` `公开入口`
- [混合分区小时用水量 / Hourly Water Demand of a Mixed District](https://zenodo.org/records/11045013) — 供水商记录的 2016 年 1 月至 2021 年 3 月小时级用水量。 `现场实测` `公开入口`
- [佛罗里达水需求数据 / Water demand datasets](https://data.mendeley.com/datasets/4yhprsgjrf/1) — 含佛罗里达 Hillsborough 县生产及储水设施小时进出流量。 `现场实测` `公开入口`
- [水库出流需求数据 / SOWEKI Water Demand Dataset](https://zenodo.org/records/19627517) — 小型乡村供水区域真实水库出流记录，保留现实数据质量问题。 `现场实测` `公开入口`
- [德国智能水表用水数据 / Smart Meter Water Consumption Measurements](https://zenodo.org/records/7506076) — 智能水表居民用水记录，辅助链接为补充评价数据。 `现场实测` `公开入口` · [关联资料](https://zenodo.org/records/7585347)
- [居民用水末端用途数据 / WEUSEDTO](https://zenodo.org/records/4651443) — 末端用水用途数据与分析工具，存档包含软件。 `现场实测` `公开入口` · [关联资料](https://www.sciencedirect.com/science/article/pii/S2352711022001327)
- [住宅占用、用水及用电 / Residential Household Occupancy, Water and Electricity](https://zenodo.org/records/15180141) — 8 栋住宅 122 天小时级占用与用水。 `现场实测` `公开入口`
- [那不勒斯智能水表晨间用水 / Naples smart-meter morning water use](https://zenodo.org/records/17898148) — 2016 年 1048 个水表晨间指定时段用水量，非全天序列。 `现场实测` `公开入口` · [关联资料](https://doi.org/10.1029/2025WR043200)

<a id="pump"></a>
## 泵组、能耗与设备诊断

- [供水系统水泵数据 / Water Pump Dataset for a Water Supply System](https://zenodo.org/records/13808085) — 供水系统水泵数据；变量与工况来源需进一步查看原始说明。 `来源待核实` `公开入口`
- [离心泵运行数据 / Centrifugal Pump Dataset](https://zenodo.org/records/15301820) — 供热厂锅炉除盐水离心泵的 8 个泵日 CSV；非市政二供。 `现场实测` `公开入口`
- [离心泵长尾多故障振动数据 / Centrifugal Pump Multi-Fault Vibration Dataset](https://data.mendeley.com/datasets/63gjxpn7s6/2) — 泵振动故障数据，用于长尾分类与维护研究。 `受控实验` `公开入口`
- [离心泵电流与振动故障数据 / Motor Current and Vibration Monitoring for Centrifugal Pump Faults](https://research.utwente.nl/en/datasets/motor-current-and-vibration-monitoring-dataset-for-various-faults/) — 受控实验电流、电压、振动数据，含气蚀及不对中等故障，重复实验有限。 `受控实验` `公开入口` · [关联资料](https://pmc.ncbi.nlm.nih.gov/articles/PMC10751838/)

<a id="quality"></a>
## 饮用水水质与加氯

- [饮用水水质异常竞赛 2017 / GECCO Water Quality 2017](https://zenodo.org/records/3884465) — 水质及环境时序异常检测竞赛。 `来源待核实` `公开入口`
- [饮用水水质异常竞赛 2018 / GECCO Water Quality 2018](https://zenodo.org/records/3884398) — 饮用水水质在线异常识别竞赛。 `来源待核实` `公开入口`
- [饮用水水质事件竞赛 2019 / GECCO Water Quality 2019](https://zenodo.org/records/4304080) — 水质在线事件识别竞赛数据。 `来源待核实` `公开入口`
- [纽约供水管网水质监测 / NYC Distribution Water Quality](https://data.cityofnewyork.us/d/bkwf-xfky) — 市政供水管网水质采样，包括消毒剂余量及浊度等。 `现场实测` `官方门户`
- [饮用水加氯控制 AI 竞赛 / AI for Drinking Water Chlorination Challenge](https://github.com/WaterFutures/AI-for-Drinking-Water-Chlorination-Challenge-IJCAI-25) — EPANET 管网加氯控制基准，非净水厂实测加药数据。 `仿真` `公开入口` · [关联资料](https://zenodo.org/records/20152491)

<a id="treatment"></a>
## 净水厂运行与工艺优化

- [全规模净水厂混凝剂优化数据 / Sustainable coagulant optimization dataset](https://data.mendeley.com/datasets/bjcs3rsfph/1) — 1705 条全规模净水厂日记录，含浊度、水温、pH、混凝剂投加量。 `现场实测` `公开入口`
- [巴格达多站净水厂运行数据 / Baghdad drinking water treatment dataset](https://zenodo.org/records/22817262) — 运行及水质数据，配烧杯试验和投药参考表；需区分实测与规则表。 `现场实测` `公开入口`
- [英国分散式饮用水处理试验 / UK decentralised drinking water treatment trial](https://ckan.publishing.service.gov.uk/dataset/operational-and-water-quality-data-from-a-decentralised-low-maintenance-drinking-water-tre-2020) — 2019–2020 年试验，含流量、跨膜压、ORP 和余氯。 `受控实验` `官方门户`

<a id="cyber"></a>
## 工控安全与异常检测

- [水处理工控安全试验台 / Secure Water Treatment (SWaT)](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/dataset-characteristics/swat/) — 物理水处理试验台工艺及安全事件记录；向 iTrust 申请。 `受控实验` `申请/条款限制` · [关联资料](https://www.sutd.edu.sg/itrust/itrust-labs/datasets)
- [配水工控安全试验台 / Water Distribution (WaDi)](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/dataset-characteristics/wadi/) — 物理配水试验台传感器及执行器信号；向 iTrust 申请。 `受控实验` `申请/条款限制` · [关联资料](https://www.sutd.edu.sg/itrust/itrust-labs/datasets)
- [水网工控异常检测基准 / BATADAL](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/summary-of-available-datasets/) — 仿真管网工控安全基准；按提供方访问条款获取。 `仿真` `申请/条款限制`

<a id="sewer"></a>
## 排水管道巡检与视觉识别

- [排水管道缺陷图像基准 / Sewer-ML](https://vap.aau.dk/sewer-ml/) — 丹麦水司巡检约 130 万张图像；按项目规定获取和使用。 `现场实测` `申请/条款限制` · [关联资料](https://vbn.aau.dk/en/datasets/sewer-ml/)
- [中国排水管道短视频缺陷 / VideoPipe QV-Pipe](https://videopipe.github.io/qvpipe/index.html) — 约 9600 个短视频，正常及 16 类缺陷；按项目规则获取。 `现场实测` `申请/条款限制`
- [中国排水管道长视频缺陷 / VideoPipe CCTV-Pipe](https://videopipe.github.io/cctvpipe/index.html) — 未剪辑巡检视频，用于缺陷时间定位。 `现场实测` `申请/条款限制`

<a id="drainage"></a>
## 城市排水与雨洪

- [丹麦真实排水系统数据与模型 / Bellinge urban drainage dataset](https://doi.org/10.11583/DTU.c.5029124) — 2010–2020 年降雨、管内流量与液位及 SWMM、MIKE URBAN 模型；下载见论文。 `混合来源` `公开入口` · [关联资料](https://essd.copernicus.org/articles/13/4779/2021/)
- [合流制排水水力与污染物连续监测 / Continuous sewer hydraulics and pollutant observations](https://zenodo.org/records/15783832) — 三年水力、降雨及污染物记录，含 SWMM 模型。 `混合来源` `公开入口`
- [大型城市排水物理设施实验 / Large-scale urban drainage physical facility](https://zenodo.org/records/7941067) — 降雨模拟、街道与排水设施的实验测量。 `受控实验` `公开入口`
- [降雨时空变化与排水承压流 / Rainfall variability and pressurized drainage flow](https://zenodo.org/records/15690987) — 排水仿真与论文复现脚本数据。 `混合来源` `公开入口`
- [排水管网与智能水表联合数据 / Sewer Network and Smart Water Meter Data](https://zenodo.org/records/14001028) — 供水与排水联合建模资源；数据来源细节见说明。 `来源待核实` `公开入口`

<a id="wastewater"></a>
## 污水处理

- [UCI 城市污水处理厂数据 / UCI Water Treatment Plant](https://doi.org/10.24432/C5FS4C) — 城市污水厂日测量数据，非饮用水净水厂。 `现场实测` `公开入口` · [关联资料](https://archive-beta.ics.uci.edu/dataset/106/water%2Btreatment%2Bplant)
- [丹麦污水厂营养盐去除数据 / WWTP Nutrient Removal System](https://data.mendeley.com/datasets/34rpmsxc4z/1) — Agtrup 污水厂 2 分钟过程、控制及环境数据。 `现场实测` `公开入口`
- [污水处理 N2O 高分辨率数据 / Time Series Dataset for Modeling and Forecasting N2O](https://doi.org/10.17632/xmbxhscgpr.4) — 全规模污水厂两年、2 分钟 N2O 测量。 `现场实测` `公开入口` · [关联资料](https://vbn.aau.dk/en/datasets/time-series-dataset-for-modeling-and-forecasting-of-n2o-in-wastew/)
- [墨尔本全规模污水厂数据 / Full Scale Wastewater Treatment Plant Data](https://data.mendeley.com/datasets/pprkvz3vbd/1) — Melbourne Water 与机场气象记录联结数据。 `现场实测` `公开入口`
- [活性污泥仿真代理模型数据 / BSM1/ASM surrogate benchmark](https://data.mendeley.com/datasets/g3wrt23w43/2) — 100 组活性污泥过程及出水仿真数据。 `仿真` `公开入口`
- [瑞士溢流池及污水厂进水监测 / Co-UDlabs LPICM wastewater monitoring](https://zenodo.org/records/15285089) — 溢流池及污水厂进口高频电导率、铵浓度。 `现场实测` `公开入口`

<a id="asset"></a>
## GIS 与资产管理

- [基奇纳供水管道资产 / Kitchener Water Mains](https://open-kitchenergis.opendata.arcgis.com/datasets/water-mains/explore) — 市政管道资产台账；需核验标识后再关联破损记录。 `现场实测` `官方门户` · [关联资料](https://doi.org/10.1080/09617353.2024.2369961)
- [基奇纳供水管道破损记录 / Kitchener Water Main Breaks](https://open-kitchenergis.opendata.arcgis.com/datasets/water-main-breaks/explore) — 市政供水管道破损记录，可用于失效建模。 `现场实测` `官方门户` · [关联资料](https://www.mdpi.com/2673-4591/69/1/13)
- [多伦多供水管道破损 / Toronto Watermain Breaks](https://data.urbandatacentre.ca/en/catalogue/city-toronto-watermain-breaks) — 市政破损历史目录，沿来源链接获取原始文件。 `现场实测` `官方门户`
- [管道状态评价匿名数据 / Learning Limitations pipe condition dataset](https://zenodo.org/records/21875973) — 匿名管道状态评价数据及配套研究资源。 `现场实测` `公开入口`

<a id="context"></a>
## 水源、环境与监管背景

- [中国四十年水质监测 / China water quality 1980–2022](https://essd.copernicus.org/articles/16/1137/2024/essd-16-1137-2024-assets.html) — 内陆至沿海 2384 站点、18 项指标；论文附件页提供数据入口。 `现场实测` `公开入口`
- [全球淡水水质档案 / UNEP GEMS/Water Global Freshwater Quality Archive](https://zenodo.org/records/18459694) — GEMStat 全球淡水水质开放子集。 `现场实测` `公开入口` · [关联资料](https://gemstat.org/data-gemstat/data-portal/)
- [美国水质数据门户 / US Water Quality Portal](https://waterqualitydata.epa.gov/) — 多机构离散水质监测记录。 `现场实测` `官方门户`
- [美国 USGS 水文水资源数据 / USGS Water Data for the Nation](https://waterdata.usgs.gov/) — 河流、地下水等观测数据及 API。 `现场实测` `官方门户` · [关联资料](https://api.waterdata.usgs.gov/)
- [美国饮用水系统监管及合规数据 / EPA SDWIS / ECHO](https://echo.epa.gov/tools/data-downloads) — 公共供水系统、违规及监管记录；非水厂 SCADA。 `监管记录` `官方门户` · [关联资料](https://echo.epa.gov/tools/data-downloads/sdwis-download-summary)
- [中国月度分部门用水格网 / China monthly sectoral water use](https://www.nature.com/articles/s41597-025-05400-2) — 1965–2022 年月度分部门取水量，0.1° 格网；论文含数据入口。 `衍生数据` `公开入口`
- [中国分部门水污染排放格网 / China sectoral water pollution discharges](https://www.nature.com/articles/s41597-026-06595-8) — 2007–2022 年五部门 COD、氨氮年度格网排放量。 `衍生数据` `公开入口`

<a id="related"></a>
## 相关资源与综述

- [WaterBenchmarkHub](https://waterfutures.github.io/WaterBenchmarkHub/) — 供水管网基准导航和 Python 加载器。
- [Water demand dataset review](https://zenodo.org/records/4390460) — 92 个用水数据集的元数据综述，并不代表均可下载。
- [WDDreview GitHub](https://github.com/AnnaDiMauro/WDDreview) — 上述综述的配套表格。
- [WaterBenchmarkHub GitHub](https://github.com/WaterFutures/WaterBenchmarkHub) — 基准实现与文档。
- [Awesome Public Datasets](https://github.com/awesomedata/awesome-public-datasets) — 项目结构参考与跨领域资源导航。

<a id="quick-start"></a>
## 按任务快速选数据

| 任务 | 推荐起点 |
|---|---|
| 听音探漏 | [Acoustic Based Data Acquisition for Leak Detection](https://data.mendeley.com/datasets/hkn8mxcjyz/1), [Self-supervised acoustic leakage detection data](https://zenodo.org/records/18631450), [Leak Simulations in Experimental Testbed WDS](https://data.mendeley.com/datasets/tbrnp6vrnj/1) |
| 压力与DMA漏损 | [BattLeDIM / L-Town](https://zenodo.org/records/4017659), [LeakDB](https://zenodo.org/records/13985057), [Padua pressure monitoring](https://zenodo.org/records/10185234), [WDSEventDB](https://zenodo.org/records/17547955) |
| 供水量预测 | [Battle of Water Demand Forecasting (BWDF)](https://github.com/WaterFutures/wf4bwdf), [Cross-Country Water Demand Forecasting](https://zenodo.org/records/21997262), [Hourly Water Demand of a Mixed District](https://zenodo.org/records/11045013) |
| 泵组诊断 | [Water Pump Dataset for a Water Supply System](https://zenodo.org/records/13808085), [Motor Current and Vibration Monitoring for Centrifugal Pump Faults](https://research.utwente.nl/en/datasets/motor-current-and-vibration-monitoring-dataset-for-various-faults/), [Centrifugal Pump Multi-Fault Vibration Dataset](https://data.mendeley.com/datasets/63gjxpn7s6/2) |
| 水厂投药与水质 | [Sustainable coagulant optimization dataset](https://data.mendeley.com/datasets/bjcs3rsfph/1), [Baghdad drinking water treatment dataset](https://zenodo.org/records/22817262), [GECCO Water Quality 2019](https://zenodo.org/records/4304080), [NYC Distribution Water Quality](https://data.cityofnewyork.us/d/bkwf-xfky) |
| 水力代理模型与数字孪生 | [DiTEC-WDN](https://www.nature.com/articles/s41597-025-06026-0), [Large-Scale Multipurpose WDN Benchmark Datasets](https://zenodo.org/records/11353195), [EPANET Benchmarks](https://github.com/KIOS-Research/EPANET-Benchmarks) |
| 排水巡检与排水建模 | [Sewer-ML](https://vap.aau.dk/sewer-ml/), [VideoPipe QV-Pipe](https://videopipe.github.io/qvpipe/index.html), [Bellinge urban drainage dataset](https://doi.org/10.11583/DTU.c.5029124) |

## 使用与贡献

请遵守上游数据许可与引用要求。使用时间顺序、管网或地点分组划分训练/测试集，避免滑窗重叠、同一事件跨集合等泄漏。仿真效果不代表真实水司性能。

欢迎通过 Issue 或 PR 提交数据集、失效链接和许可修正。见 [贡献指南](CONTRIBUTING.md)。

**许可：** [目录专用条款](LICENSE.md)。第三方数据仍适用原始许可条款。
