
# week13-week15 SQL, Tables, Databases, Designing Functions

课程来到最后一个 session, 介绍 SQL 和数据库, 之前写 Scheme 代码，写着写着忽然有个感受是跟写 SQL 时的思维很像，写 Scheme 时，不管要实现的代码有多长，我都要确保 `()` 里面必须返回一个值 or 表达式， 遇到一大串 Scheme 代码也自然而然将整个调用表达式当作一个值看待， 这是抽象的威力。

## 1. SQL

SQL 是用来与数据库交互的语言，它的语法是声明式的，和这门课程已经学的语言有所不同。 声明式编程语言的特点：
	1. 其“程序”是对目标结果的描述。程序员不编写怎么得到结果，而是描述想要什么结果
	2. 由解释器处理如何产生需要的结果

命令式(imperative)语言如 Python， Scheme:
	1. 程序描述具体计算过程
	2. 解释器根据执行规则执行计算。

**建表、改表**:

详见 sqlite 语法图：
https://sqlite.org/syntaxdiagrams.html

- 看一下 column-def 和 column-constraint

- 向表中插入行
	- 指定所有列的数据, `insert into table (value0, value1, value3,);`
	- 指定一列的数据，未指定的设为默认值: `insert into table(column) values(value);`

```
create table primes(n UNIQUE, prime DEFAULT 1);

INSERT INTO primes VALUES (2, 1), (3, 1);
```

- 删除表中的行: 删除满足条件的行，若不指定 where, 将删除表的所有行，但表仍在，成为空表

`delete from [table-name] where [expression]`
	
**SELECT** 查询语句：

查询语句的作用：输入一个表，构建一个新表，最简单的语法：

`SELECT [expression] AS [name], [expression] AS [name];`

写一个 SELECT 语句先后考虑以下过程：
	1. 用 From, WHERE 子句描述**输入行**;
	2. 用 GROUP BY 对上述行做分组，用 HAVING 过滤不需要出现的组;
	3. 用 SELECT 和 ORDER BY 子句对**输出行**做格式及顺序的处理

SELECT 语句的组织形式:
SELECT (步骤3) FROM (步骤1) WHERE (步骤1) GROUP BY (步骤2) HAVING (步骤2) ORDER BY (步骤3)

SELECT 语句至少包含一个或多个 column 描述, 多个用逗号隔开， column 描述是一个表达式， 后面可跟 AS 及一个列名。

- 如果 select 字面量，会创建一个只有一行的表格。
- 如果用 UNION 连接两个 select 语句，会创建一个包含两个 select 结果的表。

SELECT 表达式完整语法:

`SELECT [columns] FROM [table] WHERE [condition] ORDER BY [order];`

- columns 描述即上面提到的: `[expression] AS [name], [expression] AS [name], ...;`
- condition 和 order 都是表达式
- 表达式可以包含函数调用和数学计算表达式、字符串操作（如合并）
	- "dog" || "cat" -> "dogcat"
- 在 SELECT 表达式中，列名会计算为行值 column names evaluate to row values!!

```
create table lift as
	select 101 as chair, 2 as single, 2 as couple union
	select 102         , 0          , 3           union
	select 103         , 4          , 1;

select chair, single + 2 * couple as total from lift
```

**JOIN**

语法1：
select parent from parents, dogs where child = name and fur = 'curly';

语法2：
from ___ join ___ on ____

select parent from parents join dogs on child=name where fur='curly';

后面的语法更流行， 单纯的join会把表A中的每条与表B中的每条进行组合，得到的很多数据是没有意义的， 要用 WHERE 进行过滤, 保留符合 WHERE 条件的行

- 将一个表跟自身 join，有时要在一张表中发现一些关系，要将表与自身join， 遇到列重名和表重名的情况，表重名用 as 构建一个别名, 列重名用 "表名.列名" 指定。

`select a.parent, b.child from parents as a, parents as b where b.parent = a.child`

**聚合函数 Aggregate Functions**

- 聚合函数写在 `[columns]` 的位置，作用是把某列多行的值聚合成一行
- 常用聚合函数: max, min, sum, avg, count
	- count(distinct name), 计算不同的 name 有几行, distinct 放在一个列名前会选出不同列名的行， 类似构建 Set 的作用
	- `select max(weight), kind from animals;` 会选择最大 weight 的**一行**, 但并非所有跟在聚合函数后面的单一列名都是有意义的。

**分组 Grouping**

- 聚合函数默认对表的全部行（作为一组）进行聚合操作，得到的结果是一行， 对表进行分组——如分成3组——再执行聚合函数， 聚合函数会分别对每组执行， 得到3行结果数据。

- 加入 Group By 后的 select 语法：

`select [columns] from [table] group by [expression] having [expression];`

- group by 后面表达式的不重复的值在表中有几个，就会分成几组
- having 用来过滤分组后，哪些组需要保留， having 表达式中可以用聚合函数。

```
# 根据体重/腿数比进行分组，保留超过1条数据的组
# 实现的逻辑是，统计各种 “体重/腿数” 下有几条超过1的数据
select weight/legs, count(*) from animals group by weight/legs having count(*) > 1;
```
	- 执行过程是，对每一行计算 weight/legs 的值，然后进行分组
	- 对每组执行 having 后的表达式，过滤结果不为true的组

## 2. sqlite3 使用

```
# 创建 cs61a.db 数据库，进入交互式界面
sqlite3 cs61a.db

# 列出所有表
.tables

drop table if exists parents;
drop table if exists dogs;
drop table if exists sizes;

# 读取并执行 sql 文件
.read create_table.sql;

select * from parents;
```

- 只用来做 order 的字段无须出现在 select 中:
 `select child from parents join dogs on parents.parent = dogs.name order by height desc;`
 
- group by 的思考方式：当遇到“所有行需要满足 X 条件”的需求时，要马上考虑使用一个 `GROUP BY`, 然后在 where 中涉及到聚合操作。group by 发生的事情是，先把整个表分组（产生几个子表，类似）， 然后对每个分组分别执行聚合函数，得到的结果是group 级别的数据。如果不进行 group by，聚合函数是对表的所有行进行聚合。

## 3. Python 和 SQL

在 Python 程序中执行 SQL, 可使用内建模块 sqlite3， 用字符串构建 SQL 语句，然后执行

```py
import sqlite3

db = sqlite3.Connection('m.db') # 输入一个数据名
db.execute("create table nums select 2 union select 3;")
db.execute("insert into nums values (?), (?), (?);", range(4, 7))
print(db.execute("select * from nums;").fetchall())
db.commit()
```

## 4. SQL 练习题笔记

**识别两个列内容互换的两行是同一行**

比如，将以下两行变成一行

| name1 | name2|
| ---| --- |
| RSF | Wheel |
| Wheel | RSF |

这种情况通常出现在和自表 join 的情况，如有以下表：

```
CREATE TABLE sizes AS
  SELECT "RSF" AS room, 900 as seats    UNION
  SELECT "Wheeler"    , 700             UNION
  SELECT "Pimentel"   , 500             UNION
  SELECT "Li Ka Shing", 300             UNION
  SELECT "Stanley"    , 300             UNION
  SELECT "Morgan"     , 100             UNION
  SELECT "Soda 306"   , 80              UNION
  SELECT "Soda 310"   , 40              UNION
  SELECT "Soda 320"   , 30;
```

统计任意 2 个房间，其 seats 总数加起来大于等于 1000 的有几个组合, 这需要对自身进行 join:

```
SELECT a.room as room1, b.room as room2, a.seats + b.seats as total
    from sizes as a , sizes as b where room1 != room2 and total >= 1000 order by total desc;
```

得到结果:
```
room1        room2        total
-----------  -----------  -----
RSF          Wheeler      1600
Wheeler      RSF          1600
Pimentel     RSF          1400
RSF          Pimentel     1400
Li Ka Shing  RSF          1200
Pimentel     Wheeler      1200
RSF          Li Ka Shing  1200
RSF          Stanley      1200
Stanley      RSF          1200
Wheeler      Pimentel     1200
Li Ka Shing  Wheeler      1000
Morgan       RSF          1000
RSF          Morgan       1000
Stanley      Wheeler      1000
Wheeler      Li Ka Shing  1000
Wheeler      Stanley      1000
```

可以看到 join 的结果有一些是多余的，因为 join 是计算两表以行为单位的所有组合, 这两行我们只需要一个即可

```
RSF          Wheeler      1600
Wheeler      RSF          1600
```

怎么移除其中的一行？我们发现 room1, room2 两列都是字符串, 对这两列进行比大小, 规定只保留第一列比第二列小的情况, 就会移除第二行, 只要在 where 子句中加 `room1 < room2` 即可

## 5. 最后的例子

### 1. 关于 Tree

树结构在计算机科学中是个抽象的概念，它表示一种包含自身结构的结构，一个树可包含其他的树，比如
	- 嵌套的列表，`[5, [6, 7], 8, [9, 10]]`
	- Scheme 中的表达式, `(+ 5 (- 6 7) 8 (* (- 9) 10))`
	- HTML 结构
都是树的结构，对树结构的处理通常是对树及它的子树做递归调用，本课程学习递归的主要原因就是为了操作树结构数据。

**树结构的问题解决**

问题1：写一个函数 bigs, 接受一个树的实例，树的label都是整数， 返回该树中 label 比其所有父级节点 label 都大的节点的数量

```
def bigs(t):
	"""Return the number of nodes in t that are larger than all their ancestors
	
	>>> a = Tree(1, [Tree(4, [Tree(4), Tree(5)]), Tree(3, [Tree(0, [Tree(2)])])])
	>>> bigs(a)
	4
	"""
```

1. 首先理解题目要求的，对于 “该树中 label 比其父级节点 label 大的节点”，不是很直观， 这时要举一个具体例子， 并画个图， 图如下：

![solving_tree_problems](./images/solving_tree_problems.png)

2. 以图的节点为例子解题，如节点5比它的父级节点都大，算1个，节点3比它的父节点1大，算1个... 根节点算1个

3. 思考实现思路，用你能想到的方法思考其中的逻辑，比如可以有这样的逻辑 
	- `if node.label > max(ancestors):`, 实现它就要时刻保持一个父级的列表，也可以是
	- `if node.label > max_ancestor`, 实现它要保存一个最大的父级节点
	- 同时，还要记录目前为止符合要求的节点有多少个
	- 这要求我们在一个bigs中再定义一个递归函数，由它的参数记录目前最大的节点，它返回符合的节点数量

```
def bigs(t)
	def f(a, x):
		if a.label > x:
			return 1 + sum([f(b, a.label) for b in a.branches])
		else:
			return sum([f(b, x) for b in a.branches])
	return f(t, t.label-1) # -1 是为了保证 a 是根节点时，能计数1
```

**对递归函数结果的聚合**：上面的代码 `sum([f(b, x) for b in a.branches])` 使用 sum 对递归函数的结果进行聚合，除此以外，也可以设置一个外部变量(如 `sum = [0]`)， 在递归函数的执行过程中改变这个变量得到最终结果。

### 2. 设计程序的步骤

![how_to_design_programs](./images/how_to_design_programs.png)

- 先想用什么数据结构来表示要解决的问题，举具体的例子
- 定义函数的 signature, 重点是确定程序参数是什么，返回什么，用例子来跑一遍要写的程序, 程序对数据做哪些处理
- 写程序的大纲，第一步做什么，第二做什么，用什么控制结构
- 写具体的过程，先以具体的例子为主，不要一开始就考虑通用情况

- √ videos: SQL(1.29)
- √ videos: Tables(1.29)
- √ hw10: SQL(1.30)
- √ videos: Aggregation(1.31)
- √ videos: Databases(1.31)
- √ lab12: SQL(2.1)
- √ Disc12: SQL(2.1)
- √ videos: Designing Functions(2.1)