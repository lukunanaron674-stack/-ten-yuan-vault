# GitHub 外部前人研究吸收｜视野与层级 v0.1

日期 2026-12-03。目标：减少全仓检索次数，保持包含关系真实，适配 674-148 视野系统。以下是**设计借鉴**，不是已经安装的工具。

## 前人做了什么 → 学到的机制 → 本仓应用

| 项目 | 前人一句话 | 吸收 | 不照搬 |
|---|---|---|---|
| [sourcegraph/zoekt](https://github.com/sourcegraph/zoekt) | 三元组倒排索引实现代码全文与正则检索 | 给文件正文做本地增量全文索引，按路径过滤；命中后读原文 | 不把全文相似判成父子关系；暂不强制部署服务器 |
| [tree-sitter/tree-sitter](https://github.com/tree-sitter/tree-sitter) | 增量解析源代码并维护语法树 | 对脚本与结构化源码解析真实定义/引用；非代码 MD/Canvas 另用解析器 | 语法树不等于仓库目录树 |
| [ast-grep/ast-grep](https://github.com/ast-grep/ast-grep) | 按 AST 结构匹配、审计与改写代码 | 只对自动化脚本的重复模式、调用点做结构审计 | 不对知识库正文批量重写 |
| [neo4j-labs/neosemantics](https://github.com/neo4j-labs/neosemantics) | 用 RDF/SHACL 表达并校验图谱语义 | 借鉴关系类型与约束：contains / references / derivedFrom / relatedTo / duplicateCandidate | 目前无需上 Neo4j；JSONL 边表足够 |

## 无向量尺标视野树
- V+2 仓库群/项目域
- V+1 真实父目录
- V0 当前主题主节点＋同级主要/次要节点
- V-1 子目录/直属文件
- V-2 细节文件与文内证据
- 横向关系独立显示，不混入 contains；多中心点须标主次。

## 数据结构与验证
- nodes: `repo, ref, path, sha, kind, parent_path, topic, status`。
- edges: `from, to, type, evidence_path, evidence_span, confidence`；真实路径父子为 verified，语义边需证据。
- 每次查询：索引查找→层级扩展→原文核验→反馈索引；失效路径自动标记 stale，不自动删除。
- 重复：内容 SHA 相同仅为重复候选；不同路径同名不等于重复。

## 旧素材失联处理
“澈”旧租用电脑上的原始运行数据未证实可恢复；保留 GitHub 现存角色卡、四宫格经验文档，后续若用户提供图片，按图片证据恢复镜头/造型特征并标记 reconstruction，不冒充 original。入口：`黎黎隆项目/03_角色/角色库/01_角色卡/CH-001_澈.md`、`黎黎隆项目/角色魅力实验/B端/results/examples/H3角色素材化_澈式半身动态四宫格经验_20260923.md`。

## 执行优先级
P0 目录真实包含索引与按路径定位；P1 全文检索与 MD/Canvas 引用边；P2 失效/重复/孤儿审计；P3 可视化与本地部署。与 674-148、674-276、674-294 复用，不新造通用视野引擎。
