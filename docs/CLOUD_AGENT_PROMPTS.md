# Cloud Agent 委派 Prompt（备用）

骨架与实现已在本地完成。若后续用 Cloud Agent 迭代，可复制以下 prompt。

## Prompt A：单次委派

```
请阅读 docs/SPEC.md，实现本地计算器：

1. src/calculator.py：纯计算逻辑（含除零、小数、连续运算）
2. src/app.py：CustomTkinter GUI，按钮绑定 calculator
3. tests/test_calculator.py：至少 10 个 pytest 用例
4. 更新 README：安装、运行、测试、Windows pyinstaller 打包说明

约束：
- pytest 必须在无 GUI 环境下通过
- 不要改 docs/SPEC.md 的功能范围
- 完成后开 PR，PR 描述列出测试用例和项目结构
```

## Prompt B：Multitask 并行

```
/multitask

阅读 docs/SPEC.md，并行完成以下独立子任务：

子任务 1：src/calculator.py + tests/test_calculator.py（pytest 必须通过）
子任务 2：src/app.py CustomTkinter GUI，接入 calculator
子任务 3：完善 README.md，含 pyinstaller 打包命令

各子任务改不同文件，避免冲突。完成后汇总并开 PR。
```

## GitHub 推送（若尚未完成）

```powershell
git remote add origin https://github.com/<你的用户名>/local-calculator.git
git push -u origin main
```

然后在 [Cursor Integrations](https://cursor.com/settings/integrations) 连接 GitHub 并授权该仓库。
