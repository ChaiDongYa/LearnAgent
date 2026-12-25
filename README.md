# LearnAgent

用 Python 手写一个终端 Agent。每天先预测结果，再自己实现，最后用反例检查。

## 第一次在 Mac 上练习

在终端执行以下命令。需要已安装 Git 和 Python 3。

```sh
git clone https://github.com/ChaiDongYa/LearnAgent.git
cd LearnAgent
python3 -m venv .venv
.venv/bin/python -c "print('LearnAgent 环境就绪')"
```

在编辑器或 Codex 中打开整个 `LearnAgent` 文件夹。已有本地仓库时，直接进入目录，无需再次克隆。

## 第一次在 Windows 上练习

在 PowerShell 中进入项目目录，用本机可用的 Python 3 创建虚拟环境。
如果 `python` 命令不可用，可以用 `& '实际路径\python.exe' -m venv .venv`。

```powershell
Set-Location D:\LearnAgent
python -m venv .venv
.\.venv\Scripts\python.exe -c "print('LearnAgent 环境就绪')"
```

两台电脑各自创建一次虚拟环境。第一天只用 Python 标准库，无需模型密钥。

## Day 01 · 第一次模型调用

先画出输入、模型和输出三个环节，预测下面三种情况。然后自己创建 `day01.py`，用固定回复模拟模型。

| 场景 | 预期行为 |
| --- | --- |
| 输入「你好」 | 返回「你好，练习者」 |
| 输入三个空格 | 模型调用次数为 0 |
| 模拟一次超时，再输入「你好」 | 第一次明确报错，第二次正常回答 |

思考题：如果屏幕上没有显示回答，怎样证明程序确实没有调用模型？

写好后，在 Mac 上运行 `.venv/bin/python day01.py`，在 Windows 上运行 `.\.venv\Scripts\python.exe day01.py`。

## 换电脑时同步

每次开始前在仓库目录执行 `git pull --ff-only`。如果提示分支已经分叉，先检查两边的提交。
练习结束后，确认改动、提交并推送，再换电脑。下面以第一天为例。

```sh
git status
git add day01.py
git diff --cached
git commit -m "Day 01 练习记录"
git push
```

只有成功推送的提交才能在另一台电脑上拉取。虚拟环境和本地密钥留在各自的电脑上。
