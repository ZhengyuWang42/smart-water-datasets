# Smart Water Datasets · スマート水道データセット

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![Catalog](https://img.shields.io/badge/catalog-63%20entries-blue)

**Language**: [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語**

[CSV](data/datasets.csv) | [JSON](data/datasets.json) | [貢献ガイド](CONTRIBUTING.md)

スマート水道、都市の上下水道、産業用水処理、水分野のAI研究に向けた公開データリソースの厳選カタログです。第三者のデータを転載せず、入手先を整理しています。

**初版：2026-12-16 · 63件のリソース · 13カテゴリ。**

> 公開アクセスが可能でも、オープンライセンスとは限りません。データの由来、アクセス方法、ライセンスは別々に確認してください。`check upstream` はライセンス未確認を示します。ウェブ上で提供元を確認していますが、個別ファイルのダウンロードや検証は行っていません。

## 目次

- [管網の水理モデルとシミュレーション (5)](#network)
- [漏水・圧力・管路破裂の検知 (6)](#leak)
- [音響・振動による漏水検知 (3)](#acoustic)
- [水需要予測とスマート水道メーター (9)](#demand)
- [ポンプ・エネルギー・状態監視 (4)](#pump)
- [飲料水の水質と塩素注入 (5)](#quality)
- [浄水場の運転とプロセス最適化 (3)](#treatment)
- [産業制御システムのセキュリティと異常検知 (3)](#cyber)
- [下水管路の点検と画像認識 (3)](#sewer)
- [都市排水と雨水管理 (5)](#drainage)
- [下水処理 (6)](#wastewater)
- [GISと資産管理 (4)](#asset)
- [水源・環境・規制関連データ (7)](#context)
- [関連カタログとレビュー](#related)
- [タスク別クイックスタート](#quick-start)

## 凡例

- データの由来：現場実測 / 制御実験 / シミュレーション / モデル / 混合 / 派生データ / 行政記録 / 未確認。
- アクセス：公開入口（論文やコードを経由する場合あり） / 公式ポータル / 申請・利用条件あり。
- 主リンクはデータ保管先、公式提供元、論文を優先し、関連リンクは論文、コード、補足データなどを示します。

<a id="network"></a>
## 管網の水理モデルとシミュレーション

- [EPANET Benchmarks](https://github.com/KIOS-Research/EPANET-Benchmarks) — 水理計算と最適化に利用できる EPANET 管網モデル集。 `モデル` `公開入口`
- [Water Distribution System Research Database](https://uknowledge.uky.edu/wdsrd/) — ASCE が支援する管網モデルおよびシステム概要のコレクション。 `モデル` `公開入口`
- [DiTEC-WDN](https://www.nature.com/articles/s41597-025-06026-0) — 公開されている36の管網における水理シミュレーションの状態データ。論文にデータの入手方法が記載され、関連リンクも参照可能。 `シミュレーション` `公開入口` · [関連資料](https://zenodo.org/records/17712604)
- [WDN network operation state snapshots](https://zenodo.org/records/10458197) — 5つの配水管網における需要量、ポンプ回転速度、タンク水位などの変動を含むシミュレーションデータ。 `シミュレーション` `公開入口`
- [Large-Scale Multipurpose WDN Benchmark Datasets](https://zenodo.org/records/11353195) — 複数の管網トポロジーを対象とした水理シミュレーションのベンチマーク。 `シミュレーション` `公開入口` · [関連資料](https://www.mdpi.com/2673-4591/69/1/50)

<a id="leak"></a>
## 漏水・圧力・管路破裂の検知

- [BattLeDIM / L-Town](https://zenodo.org/records/4017659) — 2年間の5分間隔の模擬SCADAデータ、INPモデル、漏水情報。過去期間と評価期間を収録。 `シミュレーション` `公開入口` · [関連資料](https://battledim.ucy.ac.cy/?page_id=33)
- [LeakDB](https://zenodo.org/records/13985057) — Net1 と Hanoi の各1,000シナリオ。データ生成器と評価ツールも提供。 `シミュレーション` `公開入口` · [関連資料](https://github.com/KIOS-Research/LeakDB)
- [Generated datasets for burst detection](https://github.com/ArieleZanfei/generated-datasets-for-burst-detection-in-water-distribution-systems) — 管路破裂検知の研究用に生成された流量・節点圧力データ。 `シミュレーション` `公開入口`
- [Padua pressure monitoring](https://zenodo.org/records/10185234) — 実際に稼働する配水管網の圧力測定データ。周波数領域の分析に利用可能。 `現場実測` `公開入口`
- [Multisource WDN anomaly dataset](https://doi.org/10.5281/zenodo.15096167) — 実際の水道事業者のデータから得た8,737件の時間別記録。18種類の異常スコアと漏水箇所への近接ラベルを含むが、生のSCADAデータではない。 `派生データ` `公開入口` · [関連資料](https://www.nature.com/articles/s41597-026-07203-5)
- [WDSEventDB](https://zenodo.org/records/17547955) — センサーを備えた物理試験設備の記録。漏水やセンサー故障などの事象を収録。 `制御実験` `公開入口`

<a id="acoustic"></a>
## 音響・振動による漏水検知

- [Acoustic Based Data Acquisition for Leak Detection](https://data.mendeley.com/datasets/hkn8mxcjyz/1) — 香港の実際に稼働する埋設水道管で収録された音響信号。 `現場実測` `公開入口`
- [Self-supervised acoustic leakage detection data](https://zenodo.org/records/18631450) — 主に屋外訓練施設で収録された約1,000件の音響データと114件の環境雑音クリップ。 `制御実験` `公開入口`
- [Leak Simulations in Experimental Testbed WDS](https://data.mendeley.com/datasets/tbrnp6vrnj/1) — 280回の制御された測定。加速度計、水中マイク、動圧データを含み、漏水と背景条件が複数設定されている。 `制御実験` `公開入口` · [関連資料](https://doi.org/10.1016/j.dib.2023.109148)

<a id="demand"></a>
## 水需要予測とスマート水道メーター

- [Battle of Water Demand Forecasting (BWDF)](https://github.com/WaterFutures/wf4bwdf) — ツールキットを通じて入手できる競技用のDMA流入量、気象、暦情報。 `現場実測` `公開入口` · [関連資料](https://zenodo.org/records/17185809)
- [Cross-Country Water Demand Forecasting](https://zenodo.org/records/21997262) — オーストリア、イタリア、カリフォルニアの261本の実測水需要時系列を含む再現用パッケージ。 `現場実測` `公開入口`
- [Hourly Water Demand of a Mixed District](https://zenodo.org/records/11045013) — 2016年1月から2021年3月までの水道事業者による時間別水需要測定値。 `現場実測` `公開入口`
- [Water demand datasets](https://data.mendeley.com/datasets/4yhprsgjrf/1) — フロリダ州ヒルズボロ郡の水生産量、貯水施設の流入・流出量の時間別データなど。 `現場実測` `公開入口`
- [SOWEKI Water Demand Dataset](https://zenodo.org/records/19627517) — 小規模な農村給水地域の貯水池流出量実測記録。現実のデータ品質上の課題も含む。 `現場実測` `公開入口`
- [Smart Meter Water Consumption Measurements](https://zenodo.org/records/7506076) — スマート水道メーターによる家庭の水使用量。別途、評価用補足データへのリンクも提供。 `現場実測` `公開入口` · [関連資料](https://zenodo.org/records/7585347)
- [WEUSEDTO](https://zenodo.org/records/4651443) — 水の用途別消費量データおよび分析ツール。データの保管先にはソフトウェアも含む。 `現場実測` `公開入口` · [関連資料](https://www.sciencedirect.com/science/article/pii/S2352711022001327)
- [Residential Household Occupancy, Water and Electricity](https://zenodo.org/records/15180141) — 8棟の住宅における122日間の時間別在宅状況と水使用量。 `現場実測` `公開入口`
- [Naples smart-meter morning water use](https://zenodo.org/records/17898148) — 2016年の1,048台の水道メーターによる朝の特定時間帯の水使用量。終日の時系列ではない。 `現場実測` `公開入口` · [関連資料](https://doi.org/10.1029/2025WR043200)

<a id="pump"></a>
## ポンプ・エネルギー・状態監視

- [Water Pump Dataset for a Water Supply System](https://zenodo.org/records/13808085) — 給水システムのポンプデータ。変数と運転条件の由来は原資料を確認すること。 `由来未確認` `公開入口`
- [Centrifugal Pump Dataset](https://zenodo.org/records/15301820) — 熱供給施設のボイラーに脱塩水を供給する遠心ポンプの8ポンプ日分のCSV。都市の二次給水データではない。 `現場実測` `公開入口`
- [Centrifugal Pump Multi-Fault Vibration Dataset](https://data.mendeley.com/datasets/63gjxpn7s6/2) — 不均衡な故障分類および保全研究のためのポンプ振動データ。 `制御実験` `公開入口`
- [Motor Current and Vibration Monitoring for Centrifugal Pump Faults](https://research.utwente.nl/en/datasets/motor-current-and-vibration-monitoring-dataset-for-various-faults/) — キャビテーションや軸心ずれなどの故障条件における電流、電圧、振動の実験データ。繰り返し測定回数は限定的。 `制御実験` `公開入口` · [関連資料](https://pmc.ncbi.nlm.nih.gov/articles/PMC10751838/)

<a id="quality"></a>
## 飲料水の水質と塩素注入

- [GECCO Water Quality 2017](https://zenodo.org/records/3884465) — 異常検知向けの水質・環境時系列データ。 `由来未確認` `公開入口`
- [GECCO Water Quality 2018](https://zenodo.org/records/3884398) — 飲料水のオンライン水質異常検知コンテスト。 `由来未確認` `公開入口`
- [GECCO Water Quality 2019](https://zenodo.org/records/4304080) — オンライン水質イベント検知コンテストのデータセット。 `由来未確認` `公開入口`
- [NYC Distribution Water Quality](https://data.cityofnewyork.us/d/bkwf-xfky) — 都市配水管網の水質モニタリング。消毒剤残留濃度、濁度などを収録。 `現場実測` `公式ポータル`
- [AI for Drinking Water Chlorination Challenge](https://github.com/WaterFutures/AI-for-Drinking-Water-Chlorination-Challenge-IJCAI-25) — EPANET に基づく配水管網の塩素注入制御ベンチマーク。浄水場の薬品注入実測値ではない。 `シミュレーション` `公開入口` · [関連資料](https://zenodo.org/records/20152491)

<a id="treatment"></a>
## 浄水場の運転とプロセス最適化

- [Sustainable coagulant optimization dataset](https://data.mendeley.com/datasets/bjcs3rsfph/1) — 実規模浄水場の日別記録1,705件。濁度、水温、pH、凝集剤注入量を含む。 `現場実測` `公開入口`
- [Baghdad drinking water treatment dataset](https://zenodo.org/records/22817262) — 運転・水質データ、ジャーテスト、薬品注入量の参照表。実測値と参照表を区別すること。 `現場実測` `公開入口`
- [UK decentralised drinking water treatment trial](https://ckan.publishing.service.gov.uk/dataset/operational-and-water-quality-data-from-a-decentralised-low-maintenance-drinking-water-tre-2020) — 2019～2020年の試験データ。流量、膜圧、酸化還元電位（ORP）、残留塩素など。 `制御実験` `公式ポータル`

<a id="cyber"></a>
## 産業制御システムのセキュリティと異常検知

- [Secure Water Treatment (SWaT)](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/dataset-characteristics/swat/) — 物理的な水処理試験設備のプロセスおよびセキュリティイベント記録。iTrust への申請が必要。 `制御実験` `申請・利用条件あり` · [関連資料](https://www.sutd.edu.sg/itrust/itrust-labs/datasets)
- [Water Distribution (WaDi)](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/dataset-characteristics/wadi/) — 物理的な配水試験設備のセンサー・アクチュエータ信号。iTrust への申請が必要。 `制御実験` `申請・利用条件あり` · [関連資料](https://www.sutd.edu.sg/itrust/itrust-labs/datasets)
- [BATADAL](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/summary-of-available-datasets/) — 模擬配水管網のサイバーセキュリティベンチマーク。提供元の利用条件に従うこと。 `シミュレーション` `申請・利用条件あり`

<a id="sewer"></a>
## 下水管路の点検と画像認識

- [Sewer-ML](https://vap.aau.dk/sewer-ml/) — デンマークの水道事業者による点検画像約130万枚。プロジェクトのアクセス・利用条件に従うこと。 `現場実測` `申請・利用条件あり` · [関連資料](https://vbn.aau.dk/en/datasets/sewer-ml/)
- [VideoPipe QV-Pipe](https://videopipe.github.io/qvpipe/index.html) — 約9,600本の短い動画。正常状態と16種類の欠陥を収録。プロジェクトのアクセス条件に従うこと。 `現場実測` `申請・利用条件あり`
- [VideoPipe CCTV-Pipe](https://videopipe.github.io/cctvpipe/index.html) — 欠陥が出現する時間位置の特定に用いる未編集の管路点検動画。 `現場実測` `申請・利用条件あり`

<a id="drainage"></a>
## 都市排水と雨水管理

- [Bellinge urban drainage dataset](https://doi.org/10.11583/DTU.c.5029124) — 2010～2020年の降雨、下水管内の流量・水位、およびSWMM・MIKE URBANモデル。論文からデータにアクセス可能。 `混合` `公開入口` · [関連資料](https://essd.copernicus.org/articles/13/4779/2021/)
- [Continuous sewer hydraulics and pollutant observations](https://zenodo.org/records/15783832) — 3年間の水理・降雨・汚濁物質の観測記録とSWMMモデル。 `混合` `公開入口`
- [Large-scale urban drainage physical facility](https://zenodo.org/records/7941067) — 降雨シミュレーター、道路、排水設備を備えた実験施設の測定データ。 `制御実験` `公開入口`
- [Rainfall variability and pressurized drainage flow](https://zenodo.org/records/15690987) — 論文の再現用スクリプトおよび排水シミュレーションデータ。 `混合` `公開入口`
- [Sewer Network and Smart Water Meter Data](https://zenodo.org/records/14001028) — 配水管網と下水管網の統合モデリング用リソース。データの由来は原資料を確認すること。 `由来未確認` `公開入口`

<a id="wastewater"></a>
## 下水処理

- [UCI Water Treatment Plant](https://doi.org/10.24432/C5FS4C) — 都市下水処理場の日別センサー測定値。飲料水の浄水場データではない。 `現場実測` `公開入口` · [関連資料](https://archive-beta.ics.uci.edu/dataset/106/water%2Btreatment%2Bplant)
- [WWTP Nutrient Removal System](https://data.mendeley.com/datasets/34rpmsxc4z/1) — Agtrup 下水処理場のプロセス、制御、環境データ。2分間隔で計測。 `現場実測` `公開入口`
- [Time Series Dataset for Modeling and Forecasting N2O](https://doi.org/10.17632/xmbxhscgpr.4) — 実規模下水処理場の2年間の亜酸化窒素（N2O）実測データ。2分間隔で計測。 `現場実測` `公開入口` · [関連資料](https://vbn.aau.dk/en/datasets/time-series-dataset-for-modeling-and-forecasting-of-n2o-in-wastew/)
- [Full Scale Wastewater Treatment Plant Data](https://data.mendeley.com/datasets/pprkvz3vbd/1) — Melbourne Water の記録と空港の気象記録を組み合わせたデータ。 `現場実測` `公開入口`
- [BSM1/ASM surrogate benchmark](https://data.mendeley.com/datasets/g3wrt23w43/2) — 代理モデル評価用の活性汚泥プロセスおよび処理水のシミュレーション100セット。 `シミュレーション` `公開入口`
- [Co-UDlabs LPICM wastewater monitoring](https://zenodo.org/records/15285089) — 合流式下水道越流水貯留槽および下水処理場流入口での電気伝導率とアンモニウム濃度の高頻度測定値。 `現場実測` `公開入口`

<a id="asset"></a>
## GISと資産管理

- [Kitchener Water Mains](https://open-kitchenergis.opendata.arcgis.com/datasets/water-mains/explore) — 自治体の水道管資産台帳。破損記録と結合する際は識別子の整合性を確認すること。 `現場実測` `公式ポータル` · [関連資料](https://doi.org/10.1080/09617353.2024.2369961)
- [Kitchener Water Main Breaks](https://open-kitchenergis.opendata.arcgis.com/datasets/water-main-breaks/explore) — 自治体の水道管破損履歴。故障予測モデルの構築に利用可能。 `現場実測` `公式ポータル` · [関連資料](https://www.mdpi.com/2673-4591/69/1/13)
- [Toronto Watermain Breaks](https://data.urbandatacentre.ca/en/catalogue/city-toronto-watermain-breaks) — 自治体の水道管破損履歴のカタログ。元ファイルは提供元のリンクから取得すること。 `現場実測` `公式ポータル`
- [Learning Limitations pipe condition dataset](https://zenodo.org/records/21875973) — 匿名化された管路状態評価データおよび関連研究リソース。 `現場実測` `公開入口`

<a id="context"></a>
## 水源・環境・規制関連データ

- [China water quality 1980–2022](https://essd.copernicus.org/articles/16/1137/2024/essd-16-1137-2024-assets.html) — 中国の内陸水域から沿岸水域までの2,384観測地点、18水質項目。論文の付属資料ページにデータリンクあり。 `現場実測` `公開入口`
- [UNEP GEMS/Water Global Freshwater Quality Archive](https://zenodo.org/records/18459694) — GEMStat の世界淡水水質データの公開サブセット。 `現場実測` `公開入口` · [関連資料](https://gemstat.org/data-gemstat/data-portal/)
- [US Water Quality Portal](https://waterqualitydata.epa.gov/) — 複数機関による個別の水質観測記録。 `現場実測` `公式ポータル`
- [USGS Water Data for the Nation](https://waterdata.usgs.gov/) — 河川・地下水などの水文観測データ。APIも利用可能。 `現場実測` `公式ポータル` · [関連資料](https://api.waterdata.usgs.gov/)
- [EPA SDWIS / ECHO](https://echo.epa.gov/tools/data-downloads) — 公共水道システム、基準違反、規制関連記録。浄水場のSCADAデータではない。 `行政記録` `公式ポータル` · [関連資料](https://echo.epa.gov/tools/data-downloads/sdwis-download-summary)
- [China monthly sectoral water use](https://www.nature.com/articles/s41597-025-05400-2) — 1965～2022年の部門別月間取水量。0.1度格子データ。論文にデータリンクあり。 `派生データ` `公開入口`
- [China sectoral water pollution discharges](https://www.nature.com/articles/s41597-026-06595-8) — 2007～2022年の5部門におけるCODとアンモニア性窒素の年間排出量格子データ。 `派生データ` `公開入口`

<a id="related"></a>
## 関連カタログとレビュー

- [WaterBenchmarkHub](https://waterfutures.github.io/WaterBenchmarkHub/) — 配水管網ベンチマークのカタログとPythonローダー。
- [Water demand dataset review](https://zenodo.org/records/4390460) — 92件の水需要データセットのメタデータレビュー。すべてがダウンロード可能と確認されたわけではありません。
- [WDDreview GitHub](https://github.com/AnnaDiMauro/WDDreview) — レビューの付属スプレッドシート。
- [WaterBenchmarkHub GitHub](https://github.com/WaterFutures/WaterBenchmarkHub) — ベンチマークの実装とドキュメント。
- [Awesome Public Datasets](https://github.com/awesomedata/awesome-public-datasets) — 本プロジェクトの参考資料であり、分野横断的なデータカタログ。

<a id="quick-start"></a>
## タスク別クイックスタート

| タスク | 推奨データ |
|---|---|
| 音響漏水検知 | [Acoustic Based Data Acquisition for Leak Detection](https://data.mendeley.com/datasets/hkn8mxcjyz/1), [Self-supervised acoustic leakage detection data](https://zenodo.org/records/18631450), [Leak Simulations in Experimental Testbed WDS](https://data.mendeley.com/datasets/tbrnp6vrnj/1) |
| 圧力・DMA漏水検知 | [BattLeDIM / L-Town](https://zenodo.org/records/4017659), [LeakDB](https://zenodo.org/records/13985057), [Padua pressure monitoring](https://zenodo.org/records/10185234), [WDSEventDB](https://zenodo.org/records/17547955) |
| 水需要予測 | [Battle of Water Demand Forecasting (BWDF)](https://github.com/WaterFutures/wf4bwdf), [Cross-Country Water Demand Forecasting](https://zenodo.org/records/21997262), [Hourly Water Demand of a Mixed District](https://zenodo.org/records/11045013) |
| ポンプ状態監視 | [Water Pump Dataset for a Water Supply System](https://zenodo.org/records/13808085), [Motor Current and Vibration Monitoring for Centrifugal Pump Faults](https://research.utwente.nl/en/datasets/motor-current-and-vibration-monitoring-dataset-for-various-faults/), [Centrifugal Pump Multi-Fault Vibration Dataset](https://data.mendeley.com/datasets/63gjxpn7s6/2) |
| 浄水場の薬品注入と水質 | [Sustainable coagulant optimization dataset](https://data.mendeley.com/datasets/bjcs3rsfph/1), [Baghdad drinking water treatment dataset](https://zenodo.org/records/22817262), [GECCO Water Quality 2019](https://zenodo.org/records/4304080), [NYC Distribution Water Quality](https://data.cityofnewyork.us/d/bkwf-xfky) |
| 水理代理モデル・デジタルツイン | [DiTEC-WDN](https://www.nature.com/articles/s41597-025-06026-0), [Large-Scale Multipurpose WDN Benchmark Datasets](https://zenodo.org/records/11353195), [EPANET Benchmarks](https://github.com/KIOS-Research/EPANET-Benchmarks) |
| 下水管路点検と排水 | [Sewer-ML](https://vap.aau.dk/sewer-ml/), [VideoPipe QV-Pipe](https://videopipe.github.io/qvpipe/index.html), [Bellinge urban drainage dataset](https://doi.org/10.11583/DTU.c.5029124) |

## 利用と貢献

提供元のデータライセンスと引用要件を遵守してください。時系列順、または地点・管網単位で学習・評価データを分割し、時間窓の重複や同一イベントの混入によるデータリークを防いでください。シミュレーション上の性能は実環境での性能を保証するものではありません。

Issue や Pull Request によるデータセット追加、訂正、リンク切れの報告を歓迎します。[貢献ガイド](CONTRIBUTING.md)を参照してください。

**ライセンス：** [カタログの利用条件](LICENSE.md)。第三者のデータには各提供元の利用条件が適用されます。
