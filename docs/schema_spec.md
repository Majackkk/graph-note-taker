# 知识网络与前端投影分离架构规范 (Architecture Spec)

## 为什么进行 MVC 解耦？
传统 Agent 生成代码容易面临“输出截断”、“语法逃逸”（如 Mermaid 遇括号崩溃）和“无网白屏”的死局。
在工业级重构后的版本中，`SKILL.md` 仅作为系统核心 Prompt 路由大模型去生成统一的数据源 (Model)，其余的解析视效统一交给位于 `templates/` 的本地 HTML 执行 (View)。

## 结构一览
- `SKILL.md`：触发探针、抽取管线与交互入口
- `docs/philosophy.md`：全息语义守恒理念解析
- `templates/`：本地离线渲染前端（HTML骨架）
- `libs/`：前端库，如 D3.js, Three.js。

## ontology_data.js 输出标准
当大模型输出【选项 3】和【选项 4】时，必须严格写入目标路径的 `ontology_data.js` 中。该文件是一个合法的纯 JavaScript 文件：

```javascript
window.ontologyData = {
  "nodes": [
    {
      "id": "root",              // 节点唯一ID
      "label": "智能体架构",      // 展示用必填标题（严禁大模型缩写！必须100%照抄原文标题）
      "level": 1,                // 层级深度（1为主干，越深数字越大）
      "summary": "【核心摘要】...<br>【局限性】...", // 全息动态标签脱水长文，允许HTML换行
      "original_text": "这是两千字的一字不差的原文段落，用于在侧边抽屉溯源..." // 新增：原生文字缓冲区
    }
  ],
  "edges": [
    {
      "source": "root",
      "target": "child_node",
      "type": "structural",      // 表示原生树状父子骨架连线
      "label": "包含"
    },
    {
      "source": "node_A",
      "target": "node_B",
      "type": "cross_link",      // 表示跨域虫洞关联（GraphRAG）
      "label": "互相冲突"
    }
  ]
};
```
