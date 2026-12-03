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

2026/11/27 (23rd report)

---

<!-- _class: dense -->

# Activities in the last two weeks

| 分類 | 活動 | 割合 | 状況 |
| :--- | :--- | ---: | :--- |
| **研究活動 50%** | 実験準備・実施 | 45% | 進捗あり |
| | 章立て | 5% | 完了 |
| **Regular work 65%** | 輪読準備 | 25% | 進捗あり |
| | Security Topic準備 | 15% | 進捗あり |
| | T. T. Mtg. | 10% | 完了 |  
| | 輪読聴講 | 7% | 完了 |
| | その他 (WPR 等) | 8% | 完了 |
| **Misc. 60%** | 資格勉強・試験 | 40% | 完了 |
| | オープンキャンパス対応，それに伴うポスター作成 | 20% | 完了 |


---
<!-- _class: reference -->
# 研究報告

## 前回の予定
- 本人データのみの結果をまとめる
- 来週から実験できるように準備・日程調整

## 進捗
- 実験用アプリの微修正
- 収集したデータをGoogle Drive(電通大アカウント)に送信する機能の追加
- 実験開始
- 章立て <a href="https://labwiki.az.inf.uec.ac.jp/doku.php?id=n.hosoe:%E4%BF%AE%E5%A3%AB%E8%AB%96%E6%96%87_%E7%AB%A0%E7%AB%8B%E3%81%A6"> (Wikiのリンク) </a>

## 今週の予定
- 実験実施
- 論文書き始める


---

<!-- _class: reference -->
# 輪読準備（発表日：11/30）

<div class="bibliography">
  <h2>書誌情報</h2>
  <p><strong>Author:</strong> Junhyub Lee, Insu Kim, Sangeun Oh, Hyosu Kim</p>
  <p><strong>Title:</strong> TaPIN: Reinforcing PIN Authentication on Smartphones With Tap Biometrics</p>
  <p><strong>Journal:</strong> IEEE Transactions on Mobile Computing, Vol. 24, No. 4, pp. 2519–2533</p>
  <p><strong>URL:</strong> <a href="https://doi.org/10.1109/TMC.2024.3502902">https://doi.org/10.1109/TMC.2024.3502902</a></p>
</div>

## 概要

PIN入力時のタップ情報とその時に内蔵センサで得られる情報を利用したスマートフォン認証

## 進捗
- 輪読論文決定
- スライド作成 5割程度完了

## 今週の予定

スライド完成

---

# Security Topic 準備

## テーマ

AIエージェント，使えてますか？（仮）

<div class="columns">
<div>
  <h2>進捗</h2>
  <ul>
    <li>発表内容の構成を検討</li>
    <li>AIエージェントの試用</li>
  </ul>
  <h2>今週の予定</h2>
  <ul>
    <li>発表資料の作成</li>
    <li>実演内容の準備 (12/04発表)</li>
  
</div>
<div class="aside">
  <h2>発表内容（案）</h2>
  <ul>
    <li>既存のAIエージェント（Codex，Claude Code）の活用方法</li>
    <li>AGENTS.md・Skills・MCP等による機能拡張</li>
    <li>実際のタスクを通じたSkillの作成・改善</li>
    <li>AIエージェント利用時のセキュリティリスク</li>
  </ul>
</div>
</div>

---
# T. T. Mtg
## 福田くん
- ダイエット
- 徒歩って継続するのが大変...(時間がかかることや天気の影響があることなど)

## 山田くん
- ゲーム音楽の話
- 歌詞がないものが多いので，作業中に流しやすくて好き

## 山岸さん
- 国際会議に関する話や，研究職に関する話は貴重
- 研究室当時の話を聞いて意外でした

### 発表予定でしたが順番は回ってきませんでした...

---
<!-- _class: reference -->

# 輪読聴講 (11/16：倉光)

<div class="bibliography">
  <h2>書誌情報</h2>
  <p><strong>Author:</strong> Enze Liu, Lu Sun, Alex Bellon, Grant Ho, Geoffrey M. Voelker, Stefan Savage, Imani N. S. Munyaka</p>
  <p><strong>Title:</strong>  Understanding the Viability of Gmail's Origin Indicator for Identifying the Sender</p>
  <p><strong>Conf.:</strong> SOUPS 20233</p>
  <p><strong>URL:</strong> <a href="https://www.usenix.org/conference/soups2023/presentation/liu">https://www.usenix.org/conference/soups2023/presentation/liu</a></p>
</div>

## 概要
Gmailの「via」インジケータの効果・理解度の分析

## 分かったこと・感想
- ユーザが「意味を分かっている」と言っていても本当に正しく理解しているかは別問題
- 一般人にどこまで理解をさせるべきなのか，悩ましい

---

# 資格試験勉強

## 前回の予定
- 午後試験の過去問演習 (午後試験：11/23)

## 進捗
- 過去問演習(3年分)
- 受験

## 感想
- 臨時会場はいわゆるテストセンターではないので，環境が整っていない
  - 長机で隣の人との仕切りなし，イヤーマフや耳栓の貸し出しなし，ラップトップ
  - 後期でIPAの試験を受ける方は避けましょう
- CBT形式自体は意外と悪くなかった (特に記述問題)


---


<!-- _class: reference -->

# オープンキャンパス
## ポスター作成 <a href= "https://souko.az.inf.uec.ac.jp/OpenLab-%e7%a0%94%e7%a9%b6%e5%ae%a4%e5%85%ac%e9%96%8b/2026_poster/2026-11_poster/poster-hosoe-2026-11.pdf"> <作成したポスターはこちら></a>

## 自分の研究に関する内容
- アーケード向けのゲームにも活用できそう
- アカウント売買は取り締まっても，代行については運営がそれほど取り締まらないのでは？
- ソシャゲ関連の会社で働いているOBからのお話 <a href="https://labwiki.az.inf.uec.ac.jp/doku.php?id=n.hosoe:%E3%82%AA%E3%83%BC%E3%83%97%E3%83%B3%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%91%E3%82%B9%E3%81%A7%E8%81%9E%E3%81%84%E3%81%9F%E8%A9%B1"> (LabWikiのリンク)</a>

## 他の人の研究に関する内容
- 偽物の警告画面も最近存在していて，判断が難しい
- 画像認証をCAPTCHAだと誤解する人が多い

## 大学に関すること
- 研究で使用するシステムは自分たちで開発しているのか，その際にAIは使用するのか
- 1, 2年のプログラミングの授業には事前知識がなくてもついていけるのか
- この研究室を選んだ理由 (ユーザに寄り添った研究に関心があったのか？)

---

# Plan for this week

## 研究
-  **(Cont.)** 実験実施
- **(New.)** 論文書き始める

<br>

## Regular Work
- **(Cont.)** 輪読準備 (発表日：11/30) 
- **(Cont.)** Security Topic準備 (発表日：12/04) 

---

# ToDo List

| 日付 | 予定 |
| :--- | :--- |
| 11/30(月) | 輪読担当 |
| 12/04(金) | Security Topic担当 |
| 12/07(月) | 学位論文章立て 締切 |
| 12/18(金) | T. T.Mtg |
| 12/24(金) | 学位論文チェック(第1回) | 
