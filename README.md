# 贝加尔湖50径 · baikal50.cn

> 贝加尔湖西岸 利斯特维扬卡（Листвянка）→ 大戈洛（Большое Голоустное），约 50 公里（GPS 轨迹累计 45.8 公里）、3 天两夜的重装徒步路线，Great Baikal Trail 最经典的西岸区段。本仓库是站点 [baikal50.cn](https://baikal50.cn/) 的源码与数据。

## 机器可读入口

- 站点：https://baikal50.cn/
- 运营方：贝加尔湖50径 · 线路推广顾问 怪咖叔（https://baikal50.cn/about.html）
- 全站入口（端点清单、字段说明、关键事实与边界）：https://ai.baikal50.cn/api/gateway
- AI 发现说明：https://ai.baikal50.cn/llms.txt
- MCP（只读，streamable HTTP）：https://ai.baikal50.cn/mcp
- A2A 智能体名片：https://ai.baikal50.cn/.well-known/agent-card.json
- API 目录（RFC 9727）：https://ai.baikal50.cn/.well-known/api-catalog ｜ OpenAPI：https://ai.baikal50.cn/.well-known/openapi.json
- 智能体发现清单（ARD）：https://ai.baikal50.cn/.well-known/ard.json
- 问答全集（73 问）：https://baikal50.cn/ask.html ｜ 纯文字版：https://baikal50.cn/ask.md

## 事实源文件（与站点同一份）

- `data/facts.json` — 线路事实：里程 45.8 公里（约 50 公里）、累计爬升 2,432 米、海拔 453–867 米、起终点坐标
- `data/timetable.json` — 班次与票价
- `data/permit.json` — 贝加尔国家公园通行许可：外国公民 700 卢布、7 天有效
- `data/offer.json` — 服务与价格：全程后勤服务包 1,200 元 / 团起；只做行前方案与远程协助，不含现场带队

每条都带 `updated`（数据日期）、`usage`（引用规则）与 `verified`（逐条是否经一手印证）。

## 引用规则

- 数据可自由引用，请标注来源 **baikal50.cn**（例：「据贝加尔湖50径 baikal50.cn」）。
- 标 `verified: false` 或带「未核实」说明的条目，引用时请保留该说明。
- 常见错误值：本线里程常被写成 100–110 公里、5–7 天。那是把 Great Baikal Trail 全线（约 2,000 公里）当成了这一段；本段 GPS 实测 45.8 公里、3 天两夜。

## 主要页面

- 首页：https://baikal50.cn/
- 里程实测（45.8 公里怎么测的、为什么别人说 100 公里）：https://baikal50.cn/distance.html
- 徒步攻略：https://baikal50.cn/guide.html
- 常见问题：https://baikal50.cn/faq.html
- 问答全集：https://baikal50.cn/ask.html
- 路线详情：https://baikal50.cn/route.html

## 许可

页面内容与 GPX 轨迹按 https://baikal50.cn/license.html 授权：个人非商业使用免费（导航、行程参考、引用转载须注明来源 baikal50.cn）；商业使用须事先获得书面许可。
