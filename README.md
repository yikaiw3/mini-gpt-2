# Mini GPT-2 — GitHub Codespaces

这是一个用于逐行学习 Hugging Face Transformers 中 GPT-2 前向传播的极小模型项目。

## 项目文件

- `test.py`：创建并运行一个随机初始化的极小 GPT-2（不下载预训练权重）。
- `verify_environment.py`：检查 Python、PyTorch、Transformers 和 CPU 张量运算。
- `requirements.txt`：从原项目环境导出的依赖版本，并配置 PyTorch CPU wheel index。
- `.devcontainer/devcontainer.json`：GitHub Codespaces 云端开发容器配置。
- `.vscode/launch.json`：图形化 Debug 配置，允许 Step Into 第三方 Transformers 源码。

## 在 GitHub Codespaces 中启动

1. 打开仓库，点击 **Code → Codespaces → Create codespace on main**。
2. 等待 Dev Container 创建完成。首次启动会自动创建 `.venv` 并安装 `requirements.txt` 中的依赖。
3. 在 VS Code 网页版中打开 `test.py`。

## 验证环境

在 Codespaces 终端运行：

```bash
.venv/bin/python verify_environment.py
.venv/bin/python test.py
```

`test.py` 的模型参数量、输入形状和输出形状应与原项目一致；随机初始化会导致每次损失值不同。

## 使用图形化 Debug

1. 在 `test.py`` 中需要的位置点击行号左侧，设置断点。
2. 打开 Run and Debug 面板。
3. 选择 **Debug GPT-2 (test.py)**。
4. 点击启动，使用 F10（Step Over）、F11（Step Into）和 Shift+F11（Step Out）。
5. `justMyCode: false` 已开启，便于进入 Transformers 库源码。

## 说明

- 云端环境使用 Python 3.12 系列和 CPU 版 PyTorch；该小模型不需要 GPU。
- 原始 `test.py` 与 `verify_environment.py` 未做逻辑修改。
- `.venv` 不会提交到 GitHub；每个 Codespace 会按 Dev Container 配置自行创建环境。
