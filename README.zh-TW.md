# Smart Water Datasets · 智慧水務開放資料集

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![Catalog](https://img.shields.io/badge/catalog-63%20entries-blue)

**Language**: [English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md)

[CSV](data/datasets.csv) | [JSON](data/datasets.json) | [貢獻指南](CONTRIBUTING.md)

面向智慧水務、城市供排水、工業水處理和水務 AI 的精選公開資料資源目錄。僅索引資料，不鏡像第三方資料。

**初版：2026-12-16｜63 條資源｜13 個分類。**

> 公開可訪問不等於開放授權。資料來源、訪問方式和授權分別標注；`check upstream` 表示授權未核實。入口經網頁檢索核對，不代表已下載或驗證所有文件。

## 分類目錄

- [管網水力模型與模擬 (5)](#network)
- [漏損、壓力與爆管檢測 (6)](#leak)
- [聲學與振動漏損檢測 (3)](#acoustic)
- [需水預測與智能水表 (9)](#demand)
- [泵組、能耗與設備診斷 (4)](#pump)
- [飲用水水質與加氯 (5)](#quality)
- [淨水廠運行與工藝最佳化 (3)](#treatment)
- [工控安全與異常檢測 (3)](#cyber)
- [排水管道巡檢與視覺識別 (3)](#sewer)
- [城市排水與雨洪 (5)](#drainage)
- [污水處理 (6)](#wastewater)
- [GIS 與資產管理 (4)](#asset)
- [水源、環境與監管背景 (7)](#context)
- [相關資源與綜述](#related)
- [按任務快速選資料](#quick-start)

## 標注規則

- 來源：現場實測 / 受控實驗 / 模擬 / 模型 / 混合來源 / 衍生資料 / 監管紀錄 / 來源待核實。
- 訪問：公開入口（可能通過論文或代碼取得）、官方門戶、申請/條款限制。
- 主連結優先原始存檔、官方機構或論文；關聯連結可能是論文、代碼或補充資料。

<a id="network"></a>
## 管網水力模型與模擬

- [EPANET 基準管網 / EPANET Benchmarks](https://github.com/KIOS-Research/EPANET-Benchmarks) — EPANET 管網模型集合，適合水力計算和最佳化。 `模型` `公開入口`
- [肯塔基大學供水管網研究資料庫 / Water Distribution System Research Database](https://uknowledge.uky.edu/wdsrd/) — ASCE 支持的管網模型及系統描述集合。 `模型` `公開入口`
- [大規模水力工況資料 / DiTEC-WDN](https://www.nature.com/articles/s41597-025-06026-0) — 36 個公開管網的水力模擬工況；主連結論文含資料可用性說明，輔助連結為代碼。 `模擬` `公開入口` · [關聯資料](https://zenodo.org/records/17712604)
- [管網運行狀態快照 / WDN network operation state snapshots](https://zenodo.org/records/10458197) — 5 個管網的需求、泵速、水箱液位等配置模擬工況。 `模擬` `公開入口`
- [多用途管網深度學習基準 / Large-Scale Multipurpose WDN Benchmark Datasets](https://zenodo.org/records/11353195) — 面向多種拓撲的水力模擬基準。 `模擬` `公開入口` · [關聯資料](https://www.mdpi.com/2673-4591/69/1/50)

<a id="leak"></a>
## 漏損、壓力與爆管檢測

- [管網漏損檢測與定位競賽 / BattLeDIM / L-Town](https://zenodo.org/records/4017659) — 兩年模擬 SCADA（5 分鐘）、INP 模型及漏損紀錄，含歷史與評價時段。 `模擬` `公開入口` · [關聯資料](https://battledim.ucy.ac.cy/?page_id=33)
- [漏損診斷模擬基準 / LeakDB](https://zenodo.org/records/13985057) — Net1 與 Hanoi 各 1000 個情景，另有生成器和評分工具。 `模擬` `公開入口` · [關聯資料](https://github.com/KIOS-Research/LeakDB)
- [爆管檢測生成資料 / Generated datasets for burst detection](https://github.com/ArieleZanfei/generated-datasets-for-burst-detection-in-water-distribution-systems) — 用於爆管檢測的生成流量、節點壓力資料。 `模擬` `公開入口`
- [帕多瓦管網壓力監測 / Padua pressure monitoring](https://zenodo.org/records/10185234) — 實際管網壓力紀錄，可開展頻域分析。 `現場實測` `公開入口`
- [斯洛伐克多源管網異常資料 / Multisource WDN anomaly dataset](https://doi.org/10.5281/zenodo.15096167) — 基於真實水司資料的8737條小時紀錄：18個異常分數及漏損鄰近標籤，並非原始SCADA。 `衍生資料` `公開入口` · [關聯資料](https://www.nature.com/articles/s41597-026-07203-5)
- [供水試驗台多類異常事件資料 / WDSEventDB](https://zenodo.org/records/17547955) — 帶感測器的物理試驗台紀錄，含漏損及感測器故障等事件。 `受控實驗` `公開入口`

<a id="acoustic"></a>
## 聲學與振動漏損檢測

- [香港真實埋地管網聲學漏損資料 / Acoustic Based Data Acquisition for Leak Detection](https://data.mendeley.com/datasets/hkn8mxcjyz/1) — 香港實際埋地管網錄制的聲學信號。 `現場實測` `公開入口`
- [東莞漏損聲學資料 / Self-supervised acoustic leakage detection data](https://zenodo.org/records/18631450) — 約 1000 條聲學資料主要來自室外訓練基地，另有 114 條環境噪聲片段。 `受控實驗` `公開入口`
- [多感測器漏損實驗台資料 / Leak Simulations in Experimental Testbed WDS](https://data.mendeley.com/datasets/tbrnp6vrnj/1) — 280 次受控測量，含加速度、水聽器、動態壓力以及多種漏損和背景工況。 `受控實驗` `公開入口` · [關聯資料](https://doi.org/10.1016/j.dib.2023.109148)

<a id="demand"></a>
## 需水預測與智能水表

- [供水需求預測競賽 / Battle of Water Demand Forecasting (BWDF)](https://github.com/WaterFutures/wf4bwdf) — 通過工具包訪問競賽 DMA 進水、氣象及日曆資訊。 `現場實測` `公開入口` · [關聯資料](https://zenodo.org/records/17185809)
- [跨國真實需水預測基準 / Cross-Country Water Demand Forecasting](https://zenodo.org/records/21997262) — 奧地利、意大利、加州 261 條真實需求序列復現包。 `現場實測` `公開入口`
- [混合分區小時用水量 / Hourly Water Demand of a Mixed District](https://zenodo.org/records/11045013) — 供水商紀錄的 2016 年 1 月至 2021 年 3 月每小時用水量。 `現場實測` `公開入口`
- [佛羅里達水需求資料 / Water demand datasets](https://data.mendeley.com/datasets/4yhprsgjrf/1) — 含佛羅里達 Hillsborough 縣生產及儲水設施小時進出流量。 `現場實測` `公開入口`
- [水庫出流需求資料 / SOWEKI Water Demand Dataset](https://zenodo.org/records/19627517) — 小型鄉村供水區域真實水庫出流紀錄，保留現實資料質量問題。 `現場實測` `公開入口`
- [德國智能水表用水資料 / Smart Meter Water Consumption Measurements](https://zenodo.org/records/7506076) — 智能水表居民用水紀錄，輔助連結為補充評價資料。 `現場實測` `公開入口` · [關聯資料](https://zenodo.org/records/7585347)
- [居民用水終端用途資料 / WEUSEDTO](https://zenodo.org/records/4651443) — 末端用水用途資料與分析工具，存檔包含軟體。 `現場實測` `公開入口` · [關聯資料](https://www.sciencedirect.com/science/article/pii/S2352711022001327)
- [住宅佔用、用水及用電 / Residential Household Occupancy, Water and Electricity](https://zenodo.org/records/15180141) — 8 棟住宅 122 天每小時佔用與用水。 `現場實測` `公開入口`
- [那不勒斯智能水表晨間用水 / Naples smart-meter morning water use](https://zenodo.org/records/17898148) — 2016 年 1048 個水表晨間指定時段用水量，非全天序列。 `現場實測` `公開入口` · [關聯資料](https://doi.org/10.1029/2025WR043200)

<a id="pump"></a>
## 泵組、能耗與設備診斷

- [供水系統水泵資料 / Water Pump Dataset for a Water Supply System](https://zenodo.org/records/13808085) — 供水系統水泵資料；變數與工況來源需進一步查看原始說明。 `來源待核實` `公開入口`
- [離心泵運行資料 / Centrifugal Pump Dataset](https://zenodo.org/records/15301820) — 供熱廠鍋爐除鹽水離心泵的 8 個泵日 CSV；非市政二供。 `現場實測` `公開入口`
- [離心泵長尾多故障振動資料 / Centrifugal Pump Multi-Fault Vibration Dataset](https://data.mendeley.com/datasets/63gjxpn7s6/2) — 泵振動故障資料，用於長尾分類與維護研究。 `受控實驗` `公開入口`
- [離心泵電流與振動故障資料 / Motor Current and Vibration Monitoring for Centrifugal Pump Faults](https://research.utwente.nl/en/datasets/motor-current-and-vibration-monitoring-dataset-for-various-faults/) — 受控實驗電流、電壓、振動資料，含氣蝕及不對中等故障，重復實驗有限。 `受控實驗` `公開入口` · [關聯資料](https://pmc.ncbi.nlm.nih.gov/articles/PMC10751838/)

<a id="quality"></a>
## 飲用水水質與加氯

- [飲用水水質異常競賽 2017 / GECCO Water Quality 2017](https://zenodo.org/records/3884465) — 水質及環境時序異常檢測競賽。 `來源待核實` `公開入口`
- [飲用水水質異常競賽 2018 / GECCO Water Quality 2018](https://zenodo.org/records/3884398) — 飲用水水質在線異常識別競賽。 `來源待核實` `公開入口`
- [飲用水水質事件競賽 2019 / GECCO Water Quality 2019](https://zenodo.org/records/4304080) — 水質在線事件識別競賽資料。 `來源待核實` `公開入口`
- [紐約供水管網水質監測 / NYC Distribution Water Quality](https://data.cityofnewyork.us/d/bkwf-xfky) — 市政供水管網水質取樣，包括消毒劑餘量及濁度等。 `現場實測` `官方門戶`
- [飲用水加氯控制 AI 競賽 / AI for Drinking Water Chlorination Challenge](https://github.com/WaterFutures/AI-for-Drinking-Water-Chlorination-Challenge-IJCAI-25) — EPANET 管網加氯控制基準，非淨水廠實測加藥資料。 `模擬` `公開入口` · [關聯資料](https://zenodo.org/records/20152491)

<a id="treatment"></a>
## 淨水廠運行與工藝最佳化

- [全規模淨水廠混凝劑最佳化資料 / Sustainable coagulant optimization dataset](https://data.mendeley.com/datasets/bjcs3rsfph/1) — 1705 條全規模淨水廠日紀錄，含濁度、水溫、pH、混凝劑投加量。 `現場實測` `公開入口`
- [巴格達多站淨水廠運行資料 / Baghdad drinking water treatment dataset](https://zenodo.org/records/22817262) — 運行及水質資料，配燒杯試驗和投藥參考表；需區分實測與規則表。 `現場實測` `公開入口`
- [英國分散式飲用水處理試驗 / UK decentralised drinking water treatment trial](https://ckan.publishing.service.gov.uk/dataset/operational-and-water-quality-data-from-a-decentralised-low-maintenance-drinking-water-tre-2020) — 2019–2020 年試驗，含流量、跨膜壓、ORP 和余氯。 `受控實驗` `官方門戶`

<a id="cyber"></a>
## 工控安全與異常檢測

- [水處理工控安全試驗台 / Secure Water Treatment (SWaT)](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/dataset-characteristics/swat/) — 物理水處理試驗台工藝及安全事件紀錄；向 iTrust 申請。 `受控實驗` `申請/條款限制` · [關聯資料](https://www.sutd.edu.sg/itrust/itrust-labs/datasets)
- [配水工控安全試驗台 / Water Distribution (WaDi)](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/dataset-characteristics/wadi/) — 物理配水試驗台感測器及執行器信號；向 iTrust 申請。 `受控實驗` `申請/條款限制` · [關聯資料](https://www.sutd.edu.sg/itrust/itrust-labs/datasets)
- [水網工控異常檢測基準 / BATADAL](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/summary-of-available-datasets/) — 模擬管網工控安全基準；按提供方訪問條款獲取。 `模擬` `申請/條款限制`

<a id="sewer"></a>
## 排水管道巡檢與視覺識別

- [排水管道缺陷圖像基準 / Sewer-ML](https://vap.aau.dk/sewer-ml/) — 丹麥水司巡檢約 130 萬張圖像；按項目規定獲取和使用。 `現場實測` `申請/條款限制` · [關聯資料](https://vbn.aau.dk/en/datasets/sewer-ml/)
- [中國排水管道短影片缺陷 / VideoPipe QV-Pipe](https://videopipe.github.io/qvpipe/index.html) — 約 9600 個短影片，正常及 16 類缺陷；按項目規則獲取。 `現場實測` `申請/條款限制`
- [中國排水管道長影片缺陷 / VideoPipe CCTV-Pipe](https://videopipe.github.io/cctvpipe/index.html) — 未剪輯巡檢影片，用於缺陷時間定位。 `現場實測` `申請/條款限制`

<a id="drainage"></a>
## 城市排水與雨洪

- [丹麥真實排水系統資料與模型 / Bellinge urban drainage dataset](https://doi.org/10.11583/DTU.c.5029124) — 2010–2020 年降雨、管內流量與液位及 SWMM、MIKE URBAN 模型；下載見論文。 `混合來源` `公開入口` · [關聯資料](https://essd.copernicus.org/articles/13/4779/2021/)
- [合流制排水水力與污染物連續監測 / Continuous sewer hydraulics and pollutant observations](https://zenodo.org/records/15783832) — 三年水力、降雨及污染物紀錄，含 SWMM 模型。 `混合來源` `公開入口`
- [大型城市排水物理設施實驗 / Large-scale urban drainage physical facility](https://zenodo.org/records/7941067) — 降雨模擬、街道與排水設施的實驗測量。 `受控實驗` `公開入口`
- [降雨時空變化與排水承壓流 / Rainfall variability and pressurized drainage flow](https://zenodo.org/records/15690987) — 排水模擬與論文復現腳本資料。 `混合來源` `公開入口`
- [排水管網與智能水表聯合資料 / Sewer Network and Smart Water Meter Data](https://zenodo.org/records/14001028) — 供水與排水聯合建模資源；資料來源細節見說明。 `來源待核實` `公開入口`

<a id="wastewater"></a>
## 污水處理

- [UCI 城市污水處理廠資料 / UCI Water Treatment Plant](https://doi.org/10.24432/C5FS4C) — 城市污水處理廠日測量資料，非飲用水淨水廠。 `現場實測` `公開入口` · [關聯資料](https://archive-beta.ics.uci.edu/dataset/106/water%2Btreatment%2Bplant)
- [丹麥污水處理廠營養鹽去除資料 / WWTP Nutrient Removal System](https://data.mendeley.com/datasets/34rpmsxc4z/1) — Agtrup 污水處理廠 2 分鐘過程、控制及環境資料。 `現場實測` `公開入口`
- [污水處理 N2O 高分辨率資料 / Time Series Dataset for Modeling and Forecasting N2O](https://doi.org/10.17632/xmbxhscgpr.4) — 全規模污水處理廠兩年、2 分鐘 N2O 測量。 `現場實測` `公開入口` · [關聯資料](https://vbn.aau.dk/en/datasets/time-series-dataset-for-modeling-and-forecasting-of-n2o-in-wastew/)
- [墨爾本全規模污水處理廠資料 / Full Scale Wastewater Treatment Plant Data](https://data.mendeley.com/datasets/pprkvz3vbd/1) — Melbourne Water 與機場氣象紀錄聯結資料。 `現場實測` `公開入口`
- [活性污泥模擬代理模型資料 / BSM1/ASM surrogate benchmark](https://data.mendeley.com/datasets/g3wrt23w43/2) — 100 組活性污泥過程及出水模擬資料。 `模擬` `公開入口`
- [瑞士溢流池及污水處理廠進水監測 / Co-UDlabs LPICM wastewater monitoring](https://zenodo.org/records/15285089) — 溢流池及污水處理廠進口高頻電導率、銨濃度。 `現場實測` `公開入口`

<a id="asset"></a>
## GIS 與資產管理

- [基奇納供水管道資產 / Kitchener Water Mains](https://open-kitchenergis.opendata.arcgis.com/datasets/water-mains/explore) — 市政管道資產台賬；需核驗標識後再關聯破損紀錄。 `現場實測` `官方門戶` · [關聯資料](https://doi.org/10.1080/09617353.2024.2369961)
- [基奇納供水管道破損紀錄 / Kitchener Water Main Breaks](https://open-kitchenergis.opendata.arcgis.com/datasets/water-main-breaks/explore) — 市政供水管道破損紀錄，可用於失效建模。 `現場實測` `官方門戶` · [關聯資料](https://www.mdpi.com/2673-4591/69/1/13)
- [多倫多供水管道破損 / Toronto Watermain Breaks](https://data.urbandatacentre.ca/en/catalogue/city-toronto-watermain-breaks) — 市政破損歷史目錄，沿來源連結獲取原始文件。 `現場實測` `官方門戶`
- [管道狀態評價匿名資料 / Learning Limitations pipe condition dataset](https://zenodo.org/records/21875973) — 匿名管道狀態評價資料及配套研究資源。 `現場實測` `公開入口`

<a id="context"></a>
## 水源、環境與監管背景

- [中國四十年水質監測 / China water quality 1980–2022](https://essd.copernicus.org/articles/16/1137/2024/essd-16-1137-2024-assets.html) — 內陸至沿海 2384 站點、18 項指標；論文附件頁提供資料入口。 `現場實測` `公開入口`
- [全球淡水水質檔案 / UNEP GEMS/Water Global Freshwater Quality Archive](https://zenodo.org/records/18459694) — GEMStat 全球淡水水質開放子集。 `現場實測` `公開入口` · [關聯資料](https://gemstat.org/data-gemstat/data-portal/)
- [美國水質資料門戶 / US Water Quality Portal](https://waterqualitydata.epa.gov/) — 多機構離散水質監測紀錄。 `現場實測` `官方門戶`
- [美國 USGS 水文水資源資料 / USGS Water Data for the Nation](https://waterdata.usgs.gov/) — 河流、地下水等觀測資料及 API。 `現場實測` `官方門戶` · [關聯資料](https://api.waterdata.usgs.gov/)
- [美國飲用水系統監管及合規資料 / EPA SDWIS / ECHO](https://echo.epa.gov/tools/data-downloads) — 公共供水系統、違規及監管紀錄；非水廠 SCADA。 `監管紀錄` `官方門戶` · [關聯資料](https://echo.epa.gov/tools/data-downloads/sdwis-download-summary)
- [中國月度分部門用水格網 / China monthly sectoral water use](https://www.nature.com/articles/s41597-025-05400-2) — 1965–2022 年月度分部門取水量，0.1° 格網；論文含資料入口。 `衍生資料` `公開入口`
- [中國分部門水污染排放格網 / China sectoral water pollution discharges](https://www.nature.com/articles/s41597-026-06595-8) — 2007–2022 年五部門 COD、氨氮年度格網排放量。 `衍生資料` `公開入口`

<a id="related"></a>
## 相關資源與綜述

- [WaterBenchmarkHub](https://waterfutures.github.io/WaterBenchmarkHub/) — 供水管網基準導航和 Python 加載器。
- [Water demand dataset review](https://zenodo.org/records/4390460) — 92 個用水資料集的元資料綜述，並不代表均可下載。
- [WDDreview GitHub](https://github.com/AnnaDiMauro/WDDreview) — 上述綜述的配套表格。
- [WaterBenchmarkHub GitHub](https://github.com/WaterFutures/WaterBenchmarkHub) — 基準實現與文檔。
- [Awesome Public Datasets](https://github.com/awesomedata/awesome-public-datasets) — 項目結構參考與跨領域資源導航。

<a id="quick-start"></a>
## 按任務快速選資料

| 任務 | 推薦起點 |
|---|---|
| 聽音探漏 | [Acoustic Based Data Acquisition for Leak Detection](https://data.mendeley.com/datasets/hkn8mxcjyz/1), [Self-supervised acoustic leakage detection data](https://zenodo.org/records/18631450), [Leak Simulations in Experimental Testbed WDS](https://data.mendeley.com/datasets/tbrnp6vrnj/1) |
| 壓力與DMA漏損 | [BattLeDIM / L-Town](https://zenodo.org/records/4017659), [LeakDB](https://zenodo.org/records/13985057), [Padua pressure monitoring](https://zenodo.org/records/10185234), [WDSEventDB](https://zenodo.org/records/17547955) |
| 供水量預測 | [Battle of Water Demand Forecasting (BWDF)](https://github.com/WaterFutures/wf4bwdf), [Cross-Country Water Demand Forecasting](https://zenodo.org/records/21997262), [Hourly Water Demand of a Mixed District](https://zenodo.org/records/11045013) |
| 泵組診斷 | [Water Pump Dataset for a Water Supply System](https://zenodo.org/records/13808085), [Motor Current and Vibration Monitoring for Centrifugal Pump Faults](https://research.utwente.nl/en/datasets/motor-current-and-vibration-monitoring-dataset-for-various-faults/), [Centrifugal Pump Multi-Fault Vibration Dataset](https://data.mendeley.com/datasets/63gjxpn7s6/2) |
| 水廠投藥與水質 | [Sustainable coagulant optimization dataset](https://data.mendeley.com/datasets/bjcs3rsfph/1), [Baghdad drinking water treatment dataset](https://zenodo.org/records/22817262), [GECCO Water Quality 2019](https://zenodo.org/records/4304080), [NYC Distribution Water Quality](https://data.cityofnewyork.us/d/bkwf-xfky) |
| 水力代理模型與數位分身 | [DiTEC-WDN](https://www.nature.com/articles/s41597-025-06026-0), [Large-Scale Multipurpose WDN Benchmark Datasets](https://zenodo.org/records/11353195), [EPANET Benchmarks](https://github.com/KIOS-Research/EPANET-Benchmarks) |
| 排水巡檢與排水建模 | [Sewer-ML](https://vap.aau.dk/sewer-ml/), [VideoPipe QV-Pipe](https://videopipe.github.io/qvpipe/index.html), [Bellinge urban drainage dataset](https://doi.org/10.11583/DTU.c.5029124) |

## 使用與貢獻

請遵守上游資料授權與引用要求。使用時間順序、管網或地點分組劃分訓練/測試集，避免滑窗重疊、同一事件跨集合等洩漏。模擬效果不代表真實水司性能。

歡迎通過 Issue 或 PR 提交資料集、失效連結和授權修正。見 [貢獻指南](CONTRIBUTING.md)。

**授權：** [目錄專用條款](LICENSE.md)。第三方資料仍適用原始授權條款。
