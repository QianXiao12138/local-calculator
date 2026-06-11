# Local Calculator

基于 Python + CustomTkinter 的本地桌面计算器，支持四则运算与计算历史记录（最多 20 条）。

## 环境要求

- Python 3.11+
- Windows（打包 `.exe` 需在 Windows 上执行）

## 安装

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## 运行

```powershell
python -m src.app
```

## 测试

```powershell
pytest -q
```

## 打包为 exe（Windows）

```powershell
pyinstaller --onefile --windowed --name Calculator src/app.py
```

产物位于 `dist\Calculator.exe`。

## 功能

- 四则运算（从左到右计算）
- 除零提示
- 键盘输入支持
- 计算历史：每次按等号后记录「表达式 = 结果」，显示在界面下方，最多保留 20 条

## 项目结构

```
local-calculator/
├── docs/SPEC.md          # 需求说明
├── src/
│   ├── calculator.py     # 计算逻辑
│   ├── history.py        # 历史记录
│   └── app.py            # GUI
└── tests/
    ├── test_calculator.py
    └── test_history.py
```

详细需求见 [docs/SPEC.md](docs/SPEC.md)。
