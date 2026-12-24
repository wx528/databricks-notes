# Databricks IDE 扩展（VS Code 插件）

- 插件 ID：`databricks.databricks`
- 官方文档：https://docs.databricks.com/aws/en/dev-tools/vscode-ext/

这是 Databricks 官方的 VS Code 插件，用途是在 VS Code 里直接连接 Databricks 工作区，不必打开网页版的 Notebook 就能运行和调试代码。

## 前提条件

根据官方文档，使用这个插件需要：

- 至少有一个 Databricks 工作区，并且工作区里至少有一个集群（cluster）。插件不支持 SQL warehouse。
- VS Code 版本不低于 1.104.0。
- VS Code 已经配置好 Python 环境。

## 安装步骤

### 1. 安装插件

在 VS Code 的扩展面板里搜索 `Databricks`，确认发布者是 Databricks，然后安装。也可以在命令行里安装：

```bash
code --install-extension databricks.databricks
```

### 2. 登录工作区

需要先安装 Databricks CLI，然后用下面的命令登录，命令会打开浏览器完成授权，并把登录信息保存为一个配置文件（configuration profile）：

```bash
databricks auth login --host <workspace-url>
```

把 `<workspace-url>` 换成你的工作区地址，格式类似 `https://dbc-a1b2345c-d6e7.cloud.databricks.com`。

### 3. 在插件里连接工作区

1. 打开一个文件夹，然后在左侧边栏点击 Databricks 图标。
2. 在 Configuration 视图里点击 Create configuration。
3. 在弹出的输入框里填写 Databricks Host，也就是工作区地址。
4. 选择上一步生成的登录配置。

## 主要功能

- **运行 Notebook 单元格**：打开 `.py` 格式的 Databricks Notebook 时，每个单元格上方会出现 Run Cell、Run Above、Debug Cell 按钮，运行结果会显示在单独的标签页里。
- **调试**：代码在本地调试，涉及 DataFrame 的计算会发到远端集群执行，所以可以打断点查看变量。
- **运行 Python 文件**：可以把本地的 Python 文件作为任务提交到集群上运行。

## 和本仓库的关系

本仓库里的课程笔记本都是 `.py` 格式的 Databricks Notebook，可以直接用 VS Code 打开查看，单元格会按分隔线划分显示。

不过这些课程是按导入 Databricks 网页版的方式来写的，在 VS Code 插件里直接运行是否能得到相同结果，还没有验证过。最稳妥的用法仍然是导入网页版运行。
