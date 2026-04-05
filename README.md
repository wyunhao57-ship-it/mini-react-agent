# 🧠 Mini ReAct Agent

从零手写的 ReAct 推理 Agent，用于理解 LLM 工具调用原理。

---

## 📁 项目结构

```bash
mini-react-agent/
├── agent/
│   ├── __init__.py
│   ├── llm.py          # 大模型接口
│   └── react.py        # ReAct循环
├── tools/
│   └── search.py       # 工具
└── main.py             # 入口
```

---

## 🚀 运行

```bash
pip install requests
python main.py
```

---

## ⚙️ 核心设计

- 🔁 **ReAct循环**：Thought → Action → Observation → Answer  
- 🌐 **中英文混合检索**  
- 🛡️ **容错机制**：`max_turns` 防止死循环  

---

## 📌 待优化

- [ ] 工具注册器（动态扩展）  
- [ ] 多轮记忆  
- [ ] LangChain 版本  

---

## 💡 说明

该项目适合用于：
- 理解 Agent 工作机制
- 学习 ReAct 推理流程
- 搭建自己的轻量级 LLM Agent 框架
