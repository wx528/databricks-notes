# Databricks Driver for SQLTools（VS Code 插件）

- 插件 ID：`databricks.sqltools-databricks-driver`
- 官方文档：https://docs.databricks.com/dev-tools/sqltools-driver.html
- 插件市场：https://marketplace.visualstudio.com/items?itemName=databricks.sqltools-databricks-driver

这是 Databricks 官方出的 SQLTools 驱动，用途是在 VS Code 里直接对 Databricks 的 SQL warehouse 执行 SQL 查询、浏览表和视图。它本身不是独立软件，必须配合 SQLTools 这个插件一起使用。

## 当前状态

- 版本：0.4.2。
- 更新情况：更新很少。按插件市场资源文件的时间戳推算，0.4.2 大约是 2023 年 12 月上传的，之后没有新版本。
- 发布阶段：官方文档标注为公开预览版（Public Preview），不是正式发布。

所以它适合用来做轻量的 SQL 查询练习，不建议当作主力开发工具。

## 前提条件

根据官方文档，使用这个驱动需要：

- 至少有一个 Databricks 工作区，并且工作区里至少有一个 SQL warehouse。它不支持集群（cluster）。
- VS Code 版本不低于 1.70。
- 已启用 Unity Catalog 的工作区，需要至少有一个 catalog，并且这个 catalog 下至少有一个 schema。
- 已安装 SQLTools 插件（插件 ID：`mtxr.sqltools`，作者是 Matheus Teixeira）。

## 安装步骤

1. 在 VS Code 的扩展面板里搜索 `SQLTools`，选择作者为 Matheus Teixeira 的那个，点击安装。
2. 再搜索 `Databricks Driver for SQLTools`，确认发布者是 Databricks，点击安装。

## 创建连接

1. 点击左侧边栏的 SQLTools 图标。
2. 点击 Add New Connection。
3. 在选择驱动的步骤里点击 Databricks。
4. 填写连接信息：

| 字段 | 填写内容 |
| --- | --- |
| Connection name | 给这个连接起的名字，随意填写 |
| Connect using | 选择认证方式，见下方说明 |
| Host | SQL warehouse 的 Server hostname |
| Path | SQL warehouse 的 HTTP path |
| Token | 个人访问令牌（personal access token），只在选择 Hostname and Token 时填写 |
| Catalog | catalog 的名称；未启用 Unity Catalog 的工作区可以留空 |
| Schema | schema 的名称 |

Server hostname 和 HTTP path 可以在 Databricks 网页版中打开 SQL warehouse，在 Connection Details 标签页里找到。

Connect using 有两种选择：

- **Hostname and Token**：使用个人访问令牌。
- **VS Code extension (beta)**：使用 OAuth 登录，需要驱动版本 0.4.2 及以上，并且要先安装 Databricks IDE 扩展。在 Command Palette 里填写工作区地址，然后在浏览器里完成授权。

5. 点击 Test Connection，测试成功后点击 Save Connection。

## 使用方法

- **运行查询**：选中一个连接后，点击 Connections 面板右上角的 New SQL File，在打开的编辑器里写 SQL，然后点击 Run on active connection，结果会显示在新的标签页里。
- **运行已有文件**：打开任意 `.sql` 文件，点击 Run on active connection。也可以选中一段 SQL 后右键选择 Run Selected Query。
- **浏览表**：在左侧边栏展开连接，再展开 schema 和 Tables，可以看到表和字段。
- **查看数据或结构**：右键某张表，选择 Show Table Records 查看数据，或选择 Describe Table 查看表结构。

## 和 Databricks IDE 扩展的区别

这两个官方插件的功能是互补的：

| 对比项 | Databricks IDE 扩展 | Databricks Driver for SQLTools |
| --- | --- | --- |
| 插件 ID | `databricks.databricks` | `databricks.sqltools-databricks-driver` |
| 依赖的计算资源 | 只支持集群，不支持 SQL warehouse | 只支持 SQL warehouse，不支持集群 |
| 主要用途 | 运行和调试 Notebook、Python 代码 | 执行 SQL 查询、浏览表 |
| 是否依赖其他插件 | 否 | 需要先安装 SQLTools |

## 和本仓库的关系

第一课建完 `employees` 表以后，可以用这个驱动连接同一个工作区，在 VS Code 里直接执行 `SELECT * FROM employees` 这样的普通 SQL 来查看结果。

不过第一课的笔记本不能整个放在这里运行，因为里面用到了 `dbutils`、`display` 和 `:csv_path` 参数，这些只在 Databricks 的 Notebook 环境里可用。
