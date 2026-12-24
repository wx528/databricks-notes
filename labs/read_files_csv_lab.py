# Databricks notebook source

# COMMAND ----------

# MAGIC %md
# MAGIC # 小实验：从 CSV 文件建表（read_files）
# MAGIC
# MAGIC 目标：在 Unity Catalog 的卷（Volume）里放一个 CSV 文件，用 `read_files` 读出来并建表，然后观察三个现象：
# MAGIC
# MAGIC 1. 类型推断会改变数据（前导零丢失）
# MAGIC 2. `CREATE TABLE IF NOT EXISTS` 不会更新已有表的数据
# MAGIC 3. 表是文件的副本，删除 CSV 不影响表
# MAGIC
# MAGIC 前提：工作区已启用 Unity Catalog，并且你对当前的 catalog 和 schema 有创建卷和表的权限。
# MAGIC `read_files` 需要 Databricks Runtime 13.3 LTS 或更高版本。
# MAGIC
# MAGIC 说明：SQL 单元格里的 `:csv_path` 是第 1 步里创建的 widget 参数，SQL 单元格不能直接使用 Python 变量。
# MAGIC 如果某个 SQL 单元格提示找不到 `:csv_path`，就把第 1 步打印出来的路径加上 `/employees.csv`，直接写进引号里。

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. 准备：取当前 catalog 和 schema，并创建路径参数

# COMMAND ----------

my_catalog = spark.sql("SELECT current_catalog()").first()[0]
my_schema = spark.sql("SELECT current_schema()").first()[0]
base = f"/Volumes/{my_catalog}/{my_schema}/myfiles"
dbutils.widgets.text("csv_path", f"{base}/employees.csv")
print(base)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. 创建卷（已存在时不会报错）

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE VOLUME IF NOT EXISTS myfiles

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. 生成样例 CSV
# MAGIC
# MAGIC `id` 故意写成带前导零的形式，留到后面观察。课程环境已经提供了 `employees.csv` 的话，跳过这一格。

# COMMAND ----------

csv = """id,name,dept,salary,hire_date
007,Ada,Engineering,12000,2020-01-15
042,Grace,Sales,9000,2019-06-01
113,Lin,Engineering,13500,2021-03-20
"""
dbutils.fs.put(f"{base}/employees.csv", csv, True)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. 确认文件已经在卷里

# COMMAND ----------

display(spark.sql(f"LIST '{base}/'"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5. 直接读取 CSV 文件

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM read_files(:csv_path, format => 'csv', header => true)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 6. 用 CSV 文件的数据创建表

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS employees
# MAGIC AS SELECT * FROM read_files(:csv_path, format => 'csv', header => true)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 7. 查询表，确认已经创建成功

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM employees

# COMMAND ----------

# MAGIC %md
# MAGIC ## 观察一：类型推断会改变数据
# MAGIC
# MAGIC 看一下表结构和 `id` 列的值：`007` 是否变成了 `7`。
# MAGIC 如果用的是课程提供的文件，请把列名换成你文件里的列名。

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE TABLE employees

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT id, name FROM employees

# COMMAND ----------

# MAGIC %md
# MAGIC 想保留前导零，可以在读取时手动指定每一列的类型：

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM read_files(:csv_path, format => 'csv', header => true,
# MAGIC   schema => 'id STRING, name STRING, dept STRING, salary INT, hire_date DATE')

# COMMAND ----------

# MAGIC %md
# MAGIC ## 观察二：IF NOT EXISTS 不会更新数据
# MAGIC
# MAGIC 先修改 CSV 的内容（把 Grace 的工资从 9000 改成 9500）：

# COMMAND ----------

csv = """id,name,dept,salary,hire_date
007,Ada,Engineering,12000,2020-01-15
042,Grace,Sales,9500,2019-06-01
113,Lin,Engineering,13500,2021-03-20
"""
dbutils.fs.put(f"{base}/employees.csv", csv, True)

# COMMAND ----------

# MAGIC %md
# MAGIC 回到第 6 步重新运行建表语句，再运行下面的查询。表里 Grace 的工资应该还是 9000，因为表已存在，建表语句被跳过了。

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT name, salary FROM employees WHERE name = 'Grace'

# COMMAND ----------

# MAGIC %md
# MAGIC 改用 `CREATE OR REPLACE TABLE` 才会用新数据替换旧表：

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE employees
# MAGIC AS SELECT * FROM read_files(:csv_path, format => 'csv', header => true)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT name, salary FROM employees WHERE name = 'Grace'

# COMMAND ----------

# MAGIC %md
# MAGIC ## 观察三：表是文件的副本
# MAGIC
# MAGIC 先看表的数据实际存在哪里。`location` 指向的是 schema 的托管存储，而不是卷里的 CSV：

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE DETAIL employees

# COMMAND ----------

# MAGIC %md
# MAGIC 然后删除卷里的 CSV 文件：

# COMMAND ----------

dbutils.fs.rm(f"{base}/employees.csv")

# COMMAND ----------

# MAGIC %md
# MAGIC 再查询一次，表里的数据应该还在：

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM employees

# COMMAND ----------

# MAGIC %md
# MAGIC ## 小结
# MAGIC
# MAGIC - SQL 单元格不能直接使用 Python 变量，可以通过 widget 把路径传进去。
# MAGIC - `read_files` 默认会推断列的类型，可能改变原始数据（例如前导零丢失），需要时用 `schema` 指定类型。
# MAGIC - `CREATE TABLE IF NOT EXISTS` 在表已存在时会跳过，不会用新数据更新表。
# MAGIC - 用 `CREATE TABLE ... AS SELECT` 建出来的表是托管表，数据是源文件的副本，之后删除源文件不影响表。
