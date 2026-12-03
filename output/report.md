---
marp: true
theme: default
size: 16:9
paginate: true
lang: ja
style: |
  section {
    background: #f2f2f2;
    color: #262626;
    font-family: "Meiryo", "Yu Gothic", sans-serif;
    font-size: 26px;
    line-height: 1.5;
    padding: 108px 76px 48px;
    justify-content: flex-start;
  }
  
  h1 {
    position: absolute;
    top: 24px;
    left: 76px;
    right: 76px;
    margin: 0;
    padding-bottom: 9px;
    border-bottom: 4px solid #8da9db;
    color: #2f5496;
    font-size: 38px;
    line-height: 1.3;
  }
  h2 { color: #2f5496; font-size: 28px; margin: 16px 0 6px; }
  p, ul, ol { margin: 6px 0 12px; }
  li { margin: 4px 0; }
  li > ul { margin: 2px 0; }
  a { color: #0563c1; overflow-wrap: anywhere; }
  strong { color: #2f5496; }
  table { display: table; width: 100%; font-size: 23px; border-collapse: collapse; margin: 8px 0; }
  th { background: #e2e9f5; color: #2f5496; }
  th, td { border-color: #c8ced8; padding: 5px 12px; }
  tr:nth-child(2n) { background: #eaf0f8; }
  section::after { color: #757070; font-size: 18px; right: 38px; bottom: 20px; }
  section.cover { justify-content: center; text-align: center; padding: 70px 125px; }
  section.cover h1 { position: static; font-size: 64px; padding-bottom: 25px; margin-bottom: 24px; }
  section.cover p { font-size: 30px; color: #757070; font-weight: bold; }
  section.dense { font-size: 23px; }
  section.dense table { font-size: 20px; }
  section.dense th, section.dense td { padding: 4px 10px; }
  section.dense h2 { font-size: 25px; margin-top: 12px; }
  section.reference { font-size: 23px; }
  section.reference li { margin: 3px 0; }
  section.reference h2 { margin-top: 14px; }
  section.application { font-size: 23px; }
  section.application img { max-width: 100%; }

  .bibliography {
    border-left: 4px solid #8da9db;
    padding-left: 20px;
    margin: 16px 0 24px;
  }
  .bibliography h2 {
    margin: 0 0 8px;
  }
  .bibliography p {
    margin: 3px 0;
    line-height: 1.5;
  }
    /* 2カラムレイアウト */
  .columns {
    display: grid;
    grid-template-columns: 2fr 3fr;
    gap: 32px;
    align-items: stretch;
    margin-top: 20px;
  }

  /* 右カラムの区切り */
  .columns > .aside {
    border-left: 4px solid #8da9db;
    padding-left: 24px;
  }

  .columns h2:first-child {
    margin-top: 0;
  }

  .columns > .aside li {
    margin-bottom: 12px;
  }
---

<!-- _class: cover -->
<!-- _paginate: false -->

# Weekly Report

Noa Hosoe

対象期間　2026/11/23 ～ 2026/11/29

報告日・年度内の報告回数　要確認

---

<!-- _class: dense -->

# Activities in the last week

| 分類 | 活動 | 活動時間 | 活動率 | 状況 |
| :--- | :--- | ---: | ---: | :--- |
| 研究 | 実験実施・データ確認／分析・システム修正・関連研究調査 | 16時間00分 | 40.00% | 進捗あり |
| 輪読 | 輪読準備 | 6時間00分 | 15.00% | 進捗あり |
| Security Topic | 発表・実演準備 | 7時間00分 | 17.50% | 進捗あり |
| 自主学習 | セキュリティ技術の学習 | 2時間00分 | 5.00% | 実施 |
| その他 | 週間報告資料の作成 | 1時間30分 | 3.75% | 実施 |
| 研究 | 論文執筆の着手 | 要確認 | 要確認 | 要確認（記録なし） |
| **合計（記録分）** |  | 32時間30分 | 81.25% |  |

活動率は週40時間を100%として算出．

---

<!-- _class: reference -->

# 研究報告

## 前回の予定との照合

- **実験実施** – 被験者実験を開始し，取得ログの欠損の有無を確認した．
  - 一部のデータは取得方法の再検討が必要．
- **論文執筆の着手** – 要確認（記録なし）．

## 進捗

- **システム修正** – Web版のCSV出力を分析しやすい形式に変更した．
- **関連研究調査** – タップ情報を利用した認証に関する論文を確認した．
- **データ分析** – 分析は進行中で，結果はまだ出ていない．

---

# 輪読準備

- **進捗**
  - 論文を精読し，提案手法と評価方法を中心にスライドを作成した．
- **前回の予定との照合**
  - スライドが完成したかは要確認（記録不足）．

---

# Security Topic 準備

- **進捗**
  - 発表準備を開始した．テーマはAIエージェントの活用方法を予定している．
  - DockerとDev Containerを調査した．コンテナ内でのCodex Sandboxの起動は失敗した．
- **前回の予定との照合**
  - 発表資料の作成状況は要確認（記録不足）．
  - 環境構築を試みた記録はあるが，実演内容の準備状況は要確認（記録不足）．

---

# 自主学習・その他

- **自主学習**
  - セキュリティ技術を学習した．
- **その他**
  - 週間報告資料を作成した．

---

# Plan for this week

- 次週の活動計画と継続・新規の区分は要確認（今回の記録に記載なし）．

---

# ToDo List

対象期間末（11/29）時点で前回資料に記載されていた予定．変更・新規追加の有無は要確認．

| 日付 | 予定 |
| :--- | :--- |
| 11/30（月） | 輪読担当 |
| 12/04（金） | Security Topic担当 |
| 12/07（月） | 学位論文章立て締切 |
| 12/18（金） | T. T. Mtg. |
| 12/24（木） | 学位論文チェック（第1回） |
