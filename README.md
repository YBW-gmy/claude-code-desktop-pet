# Claude Code Desktop Pet

桌宠提醒工具 —— 当 Claude Code 请求工具权限或向你提问时，桌面宠物会弹出提醒。

## 功能

- **权限请求提醒**：Claude Code 调用 Bash/Write/Edit 等需要确认的工具时，桌宠弹出 Approve/Deny 按钮
- **提问提醒**：Claude 使用 AskUserQuestion 向你提问时，桌宠弹出问题内容并自动消失
- **拖拽移动**：鼠标左键拖拽桌宠到屏幕任意位置
- **右键退出**：右键点击桌宠 → Quit

## 安装

```bash
pip install fastapi uvicorn

# 安装 Claude Code hooks
python install_hook.py

# 启动桌宠
python main.py
```

## 工作原理

```
Claude Code Hook (PreToolUse / PermissionRequest)
       │
       ▼
  hook_script.py ──HTTP──▶ server.py (127.0.0.1:19999)
                                  │
                                  ▼
                           state_manager.py (Queue)
                                  │
                                  ▼
                            pet_ui.py (tkinter 窗口)
```

`install_hook.py` 在 `~/.claude/settings.local.json` 注册两个 hook：

| Hook | 事件 | 触发条件 |
|------|------|----------|
| PermissionRequest | 工具需要权限确认 | Bash/Write/Edit 等 |
| PreToolUse | AskUserQuestion 调用前 | Claude 向你提问 |

## 项目结构

```
├── main.py            # 入口
├── server.py          # FastAPI 服务端（接收 hook 请求）
├── state_manager.py   # 请求队列管理
├── hook_script.py     # Claude Code hook 脚本
├── pet_ui.py          # tkinter 桌宠 UI
├── cat_drawings.py    # 像素猫绘制 + 气泡
├── config.py          # 配置
├── install_hook.py    # Hook 安装脚本
└── assets/            # Clawd 猫咪 SVG 素材
```

## 配置

编辑 `config.py`：

- `HTTP_PORT` — 服务端口（默认 19999）
- `WINDOW_WIDTH / WINDOW_HEIGHT` — 窗口尺寸
- `REQUEST_TIMEOUT_SECONDS` — 权限请求超时
- 颜色变量 — 猫咪配色
