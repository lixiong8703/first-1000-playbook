# TOURNAMENT.md — 候选池淘汰赛记录（The First $1,000 Playbook）

竞赛：The First $1,000 Playbook｜slug：`u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519`
评委 brief 顺位（REQ.md 转录 judge brief 原文要点）：1 紧扣主题（第一周 + AI agent + $1,000）→ 2 步骤带数字（产品、买家、单价、单量、启动成本、第一周收入）→ 3 七天内真到账的可信路线（算术摆出来，ramp time、手续费、失败尝试都算进去）→ 4 Agent 真干活（调研、外联、搭建、交付四环节）→ 5 短、plain、今天就能动手（第一步立刻可做，无 hype、无 filler）。
判定规则：按准则顺序找第一个有差异处定胜负，除非后一准则差异大得多。
字符数全部由脚本实测（R2 记录，见 SHORT-REVIEW.md），非眼估；全部 4 版均在 1–900 字符门内。

## 候选池（4 版）

| 版 | 字符（脚本实测） | 路线 |
|---|---|---|
| V1 | 892 | 卖 AI 接待员（FAQ 聊天机器人）给本地服务商家，银行转账收款 |
| V2 | 673 | 同产品走 Stripe 收款 |
| V3 | 505 | Upwork 接 AI 自动化单 |
| V4 | 403 | Fiverr 卖打包服务 |

## 第 1 轮：准则 3（7 天内真到账）—— V4 首轮出局

- V4 OUT：Fiverr 路线。算术虽闭合（5 x $250 x 80% = $1,000），但 Fiverr 新卖家 14 天 clearance 期才可提现 → 钱 7 天内到不了账，准则 3 直接输（事实依据 REQ.md F2）。

剩：V1、V2、V3。

## 第 2 轮：准则 2 / 3 —— V3 次轮出局

- V3 OUT：Upwork 路线。4 x $250 = $1,000 只是毛收入，平台费 0–15% 后只剩 $850–1,000；且客户批准后还有 5 天 security hold → 准则 2（收入口径不闭合）与准则 3（7 天内到账不可信）双输（事实依据 REQ.md F3）。

剩：V1、V2。

## 第 3 轮：准则 3 —— V2 出局

- V2 OUT：同产品走 Stripe 收款。算术闭合（4 x $275 − $33.10 = $1,066.90），但 Stripe 新账号首次 payout 通常 7–14 天 → 7 天内到账不可信，准则 3 输（事实依据 REQ.md F1）。

剩：V1。

## 决赛：V1 胜

- V1 是唯一同时满足“算术闭合 + 7 天真到账 + agent 四环节实干”的路线。
- V1 把 V2/V3/V4 的死法写进正文（Skip Fiverr / Upwork / Stripe），在准则 3 上对同类“上平台卖”方案形成显性优势（REQ.md 加分项 A1）。

## 冠军版本 V1 全文（892 字符，脚本实测）

> SELL AN AI RECEPTIONIST TO LOCAL BUSINESSES. No audience, no capital: the agent finds, writes and builds; you take the calls. DAY 1: Agent lists 100 dentists, salons and plumbers on Google Maps with no website chatbot, and finds each owner's email. DAYS 2-5: Agent writes each a 3-line email with one fact from their site: "I built a chatbot that answers FAQs and takes booking requests 24/7. $250, live tomorrow." Send 50/day from Gmail. Assume 5% reply and half close: 200 emails, 10 calls, 5 sales. DAYS 3-6: Build each chatbot from the business's own FAQ page on Tidio's free plan; demo it on a call; deliver. DAY 7: Paid by bank transfer (Zelle/ACH), no platform hold. MATH: 5 x $250 = $1,250; one client backs out and 4 x $250 = $1,000. COST: $0 to start. Skip Fiverr (14-day clearance), Upwork (5-day hold) and Stripe's first payout (7-14 days). START NOW: list 10 businesses near you.

- 全文来源：`main.py` 中 ENTRY（R4 目视核对与 SHORT-REVIEW.md 所载冠军行逐字一致）。
- 字符数：892，门内（1–900），余 8 字符。

## V2 / V3 / V4 全文说明

R2 未留全文，仅留裁定记录。以下为 REQ.md / SHORT-REVIEW.md 所载的各版路线与裁定摘要，不得据此还原为全文：

- V2（673 字符）：同产品走 Stripe 收款。算术 4 x $275 − $33.10 = $1,066.90（Stripe 费率 2.9% + $0.30/笔，4 笔共 $33.10）。出局原因：准则 3，Stripe 新账号首次 payout 7–14 天，7 天内到账不可信。
- V3（505 字符）：Upwork 接 AI 自动化单。算术 4 x $250 = $1,000 毛收入，平台费 0–15% 后净 $850–1,000。出局原因：准则 2/3，平台费后收入不闭合，且客户批准后 5 天 security hold，7 天内到账不可信。
- V4（403 字符）：Fiverr 卖打包服务。算术 5 x $250 x 80% = $1,000（Fiverr 抽 20%）。出局原因：准则 3，新卖家 14 天 clearance，钱 7 天内到不了账。

## 算术复核（R4 独立复算）

- 漏斗：200 封 × 5% = 10 通电话；一半成交 = 5 单。闭合。
- 收入：5 × $250 = $1,250；允许 1 单流失：4 × $250 = $1,000，恰好达标。
- 发送量：50 封/天 × 4 天（DAYS 2–5）= 200 封，口径一致。
- 手续费：银行转账 $0；启动成本 $0（Tidio 免费版 + Gmail + Google Maps）。
- 假设标注：5% 回复率与一半成交率正文明标 assume，未冒充实测。

## 确定性验证

- 两跑 sha256（R2/R3 实测）：`644b7b8f56c30501427234be61d91a483aeb4455f73d0e701463b2dbf2b1b851`。
- R4 复跑说明：R4 本轮复跑因系统 execution-risk 检查阻断（见 SHORT-REVIEW.md “R4 返工”一节），未亲手复跑；上述 sha 为 R3 独立两跑实测值，待批准后补跑复核。TOURNAMENT.md 本身不进程序输出，不影响输出 sha。

## 已接受的局限（R3 决定，R4 未改）

- M-2：892/900 余 8 字符、兜底句（回复率更低时多发邮件）未写——R3 决定不改冠军行（算术已闭合、假设已标注，改动收益低于改坏风险），记为已接受的局限。
