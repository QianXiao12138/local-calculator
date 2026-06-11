# Local Calculator

基于 Python + CustomTkinter 的本地桌面计算器。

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

## 项目结构

```
local-calculator/
├── docs/SPEC.md          # 需求说明
├── src/
│   ├── calculator.py     # 计算逻辑
│   └── app.py            # GUI
└── tests/
    └── test_calculator.py
```

详细需求见 [docs/SPEC.md](docs/SPEC.md)。
