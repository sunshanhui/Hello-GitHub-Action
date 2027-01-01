# GitHub Actions 最小演示项目

这是一个零第三方依赖的 Python 示例，用来快速体验 GitHub Actions 的触发、自动测试、手动传参和摘要输出。

## 目录结构

```text
.
├── .github/workflows/demo-ci.yml  # GitHub Actions 工作流配置
├── app.py                         # 示例代码（add、greet）
├── test_app.py                    # 标准库 unittest 测试
└── README.md
```

## 推送到 GitHub

1. 在 GitHub 新建一个空仓库（例如 `github-actions-demo`）。
2. 在本目录初始化并推送代码：

```bash
git init -b main
git add .
git commit -m "chore: add GitHub Actions demo"
git remote add origin https://github.com/<你的用户名>/github-actions-demo.git
git push -u origin main
```

## 3 个快速体验实验

1. **自动触发与查看摘要**：推送 `main` 后打开仓库的 **Actions** 标签页，点进最新的 `Demo CI` 记录，查看每个 Step 的日志和页面下方的 **Summary**。
2. **手动触发并传参**：在 Actions 左侧选中 **Demo CI**，点击右上角 **Run workflow**，修改 `自定义打招呼的名字` 后运行，观察输出与摘要变化。
3. **故意制造失败**：把 `app.py` 里的 `return a + b` 改成 `return a - b` 后提交推送（或提 PR），看 CI 变成红叉拦截；再改回来推送，看它恢复绿勾。
