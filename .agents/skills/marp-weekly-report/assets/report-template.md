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

{{AUTHOR}}

{{REPORT_DATE}} ({{REPORT_NUMBER}})

---

<!-- _class: dense -->

# Activities in the last week

| 分類 | 活動 | 活動率（%） | 状況 |
| :--- | :--- | ---: | :--- |
| {{CATEGORY}} | {{ACTIVITY}} | {{PERCENTAGE}} | {{STATUS}} |
| **合計** | | **{{TOTAL_PERCENTAGE}}** | |

---

<!-- _class: reference -->

# {{ACTIVITY_TITLE}}

## 前回の予定

- {{PREVIOUS_PLAN}}

## 進捗

- {{PROGRESS}}

## 今週の予定

- {{NEXT_PLAN}}
