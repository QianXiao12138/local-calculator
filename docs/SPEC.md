# 本地计算器 SPEC

## 功能

- 窗口应用，非命令行
- 数字 0-9、小数点
- 四则运算：加 (+)、减 (-)、乘 (×)、除 (÷)
- 等号 (=) 输出结果
- 清空 (C)、退格 (⌫)
- 除零时显示错误提示「不能除以 0」，不崩溃
- 连续运算：按从左到右顺序计算（如 `1+2×3` = 9，非运算符优先级）
- 可选：支持键盘输入数字与运算符
- 计算历史：每次按等号后记录「表达式 = 结果」，界面下方显示，最多 20 条

## 界面

- 深色背景，大按钮，结果显示区在顶部
- 适配常见 Windows 窗口宽度（约 320–400px）

## 技术

- Python 3.11+
- CustomTkinter GUI
- 计算逻辑：`src/calculator.py`（纯函数，无 GUI 依赖）
- 界面：`src/app.py`
- 不写后端，纯本地前端

## 测试

- `tests/test_calculator.py`：至少 10 个 pytest 用例
- 测试仅覆盖 `calculator.py`，不依赖 GUI 显示
- 必须覆盖：基本四则、小数、除零、连续运算、清空/退格逻辑

## 验收

- `pytest -q` 全部通过
- `python -m src.app` 能打开窗口并正常计算
- README 含：venv 安装、运行、测试、Windows `pyinstaller` 打包为 `.exe` 的步骤

## 打包

- Windows：`pyinstaller --onefile --windowed --name Calculator src/app.py`
- 产物：`dist/Calculator.exe`
