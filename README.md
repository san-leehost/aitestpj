# TaskCLI - 命令行任务管理器

这是一个简单的命令行工具，用于管理个人待办事项。

## 1. 项目目标
通过该项目演示 AI-Native 开发的全流程：需求 -> 编码 -> 测试 -> 发布。

## 2. 技术栈
- **语言**: Python 3.x
- **存储**: 本地 JSON 文件 (`tasks.json`)
- **界面**: 命令行参数 (CLI Arguments)

## 3. 功能需求 (Functional Requirements)

用户应该能够通过命令行执行以下操作：

1.  **添加任务**
    - 命令: `python task.py add "买牛奶"`
    - 行为: 创建一个新任务，状态默认为 "pending" (未完成)。

2.  **查看任务列表**
    - 命令: `python task.py list`
    - 行为: 列出所有未完成的任务，显示 ID 和描述。

3.  **完成任务**
    - 命令: `python task.py done <task_id>`
    - 行为: 将指定 ID 的任务状态标记为 "completed" (已完成)。

4.  **删除任务**
    - 命令: `python task.py delete <task_id>`
    - 行为: 物理删除指定 ID 的任务。

## 4. 数据结构 (Data Structure)
`tasks.json` 将保存如下格式的数据：
```json
[
  {
    "id": 1,
    "description": "买牛奶",
    "status": "pending",
    "created_at": "2025-12-24T10:00:00"
  }
]
```
