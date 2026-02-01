
# week11-week13 Scheme, Scheme Lists, Calculator

课程之前讲的是如何使用Python语言提供的两个最基本元素：函数和数据构建程序，此时讲第三大基本元素：程序本身。程序本身是一堆文本，只有解释器进程载入这些文本后，它们才能成为能够执行的程序。解释器本身当然也是程序，问题是，解释器执行程序时，会进行哪些计算？

很多解释器都有有优雅结构：两个互为递归的函数(mutually recursive functions), 第一个计算环境中的表达式，第二个将函数过程应用到参数上。它们互为递归是因为执行函数涉及到执行函数体中 表达式，而计算表达式又涉及调用函数。

## 1. Scheme 语法简介（部分语法）

CS61A 的 Scheme 在线解释器：
https://code.cs61a.org/

Scheme 语言规格描述:
https://insideempire.github.io/CS61A-Website-Archive/articles/scheme-spec/index.html#let

开始介绍一门函数式编程语言 Scheme, Scheme 是 Lisp 语言的方言，Lisp 是目前仍在使用的第二老的编程语言（第一是Fortran）。这里介绍它语法的一个子集。

### 1. 表达式

Scheme 程序由表达式组成，表达式要么是 call expressions, 要么是 special forms(特殊形式)

**call expression**: operator expression 后跟0到多个 operand 表达式, 操作符和操作数用括号括起来，
```
(quotient 10 2)
5

(>= 2 1)
true
```

Scheme 使用运算符前置的前缀表达式(prefix notation), 运算符一般是符号，如 `+`, `*`, 调用表达式可嵌套且跨行:
```
(+ (* 3 5) (- 10 6))
19

(+ (* 3
      (+ (* 2 4)
         (+ 3 5)))

   (+ (-10 7
      6))
)
57
```

Scheme 计算表达式的过程和 Python 一样，先计算运算符和操作数的值，然后把操作数作为入参传入运算符得到的函数并执行。

- special form: 特殊式虽然在语法上看起来像调用表达式，但计算过程不同，

**if 表达式**, 等同 Python 中的 if/else:

`(if <predicate> <consequent> <alternative>)`

if 表达式的计算过程: 解释器先计算表达式的 `<predicate>` 部分，如果得到 true, 解释器接着计算 `<consequent>` 部分，并返回其值，否则计算 `<alternative>` 返回其值。

boolean special form 和 Python 中的类似，有 and, or, not 表达式三种:

(and <exp1> <exp2> ... <exp>): 解释器从左到右依次计算表达式，只要有任何表达式的值为 false, and 表达式的值是false, 如果全部表达式计算结果为 true, and 表达式的值是最后一个表达式的值。

(or <exp1> <exp2> ... <exp>): 解释器从左到右依次计算表达式，只要有任何表达式的值计算为 true 值，该值作为 or 表达式的值，且不再计算后续表达式。如果所有表达式的值都为 false, or 表达式的值为false

(not <exp>): 如果<exp>计算为true，返回false, 反之亦然。

**Cond Expression**: 类似 Python 中 if/elif 语句的特殊式, 最后的else子句可选

```
(cond 
  (<p1> <e1>)
  (<p2> <e2>)
  ...
  (<pn> <en>)
  (else <else-expression>)
)
```

每个子句(<p1> <e1>)中的第一个表达式是 predicate, 第二个表达式叫 return expression, 
cond 表达式计算过程:
	1. 一次计算 <p1>, <p2>... <pn> 直到有一个计算为 true 值(除了 #f 外的值都算作true)
	2. 计算 predicate 为 true 时对应的 return expression，将其值作为整个表达式的值
	3. 如果没有任何一个子句是 true, 且有一个 else 子句，执行并返回 <else-expression>

### 2. 定义变量

用 define 特殊式给值绑定名称:

- **定义变量**: `(define pi 3.14)`
- **定义函数**：Scheme 中的函数叫流程(procedures), `(define (<name> <formal parameters>) <body>)`：

<name>: 是个符号，代表整个函数的名称，会和函数的定义关联；
<formal parameters>: 形参，是1个或多个名称，在函数体内会使用形参的值
<body>: 是个表达式，在调用时，解释器把形参替换为实际入参，计算整个 body 表达式产生值

定义一个平方函数：
```
(define (square x) (* x x))

(square 21)
441

(square (square 3))
81
```

定义一个平均值函数：
```
(define (average x y) (/ (+ x y) 2))
  
(average 1 3)
2
```

定义一个绝对值函数:
```
(define (abs x)
	(if (< x 0) 
	    (- x)
		x
	))
	
(abs -3)
3
```

Scheme 也有词法作用域，可以在函数内定义函数，如定义一个计算平方根的复杂流程:
```
(define (sqrt x)
  (define (good-enough? guess)
      (< (abs (- (square guess) x) ) 0.001))
  
  (define (improve guess)
      (average guess (/ x guess)))
  
  (define (sqrt-iter guess)
     (if (good-enough? guess)
	      guess
		  (sqrt-iter (improve guess))))

  (sqrt-iter 1.0))

(sqrt-iter 9)
```

**定义匿名函数**：用 lambda 特殊式: (lambda (<formal-parameters>) <body>)，这个表达式的值是个匿名函数
用 lambda 定义的函数除了没有名称，其余和 define 定义的函数一样，以下两个表达式等价:
```
(define (plus4 x) (+ x 4))
(define plus4 (lambda (x) (+ x 4)))
```

1. Scheme在执行函数时，会将函数中最后一个子句的结果作为函数的返回值。
2. define 定义函数时，不会返回这个函数，但 lambda 表达式会将定义的匿名函数作为表达式的值

**let 实现类似statement的效果**

语法：(let ([binding]) <body>)

[binding] 部分由一到多个 (<name> <expression>) 表达式组成, let 表达式最终返回 body 部分的最后一个计算的表达式的值

```
(let (
      (x 5)
      (y 10)
     )
  (print x)
  (print y)
  (+ x y)
)
```

### 3. 列表

Scheme 的列表类似 Python 中的 linked lists， 链表的元素是节点， 节点有两个属性， 一个保存节点的值， 一个保存下一个节点的引用， Scheme 中节点的概念叫 Pair。
	- `nil` 或 `()` 都表示一个空列表，用 `null?` predicate 来判断一个列表是否为空
	- 用内建函数 (cons first rest) 创建一个列表, first 可以是任何值，rest 是列表剩下的元素，其值须是列表
		- 如果第一个参数也传了 cons，它会被当作一个元素
	- 获取列表元素，用 car 获取第一个值，cdr 取除第一个值外的剩下列表，得到的值是列表
	- 用 `list? s` 来判断s是否是列表
	- 也可以用 (list ...) 传入多个参数构建一个列表，如 `list 1 2 3 4`，得到的仍然是linked list的结构
```
(define x (cons 1 2))
x
(1 . 2)

(cons 1 (cons 2 3))
(1 2 . 3)
```

实现一个获取列表长度、获取指定元素的方法:
```
(define squares (list 1 4 9 16 25))

(define (length items)
  (if (null? items)
      0
	  (+ 1 (length (cdr items)))))

(define (getitem items n) 
  (if (= n 0)
     (car items)
	 (getitem (cdr items) (- n 1))))
	 
```

**列表处理函数**

- (append s t): 接受任意数量的列表作为参数，返回一个包含所有这些列表元素的新列表。
- (map f s): 对列表s的每个元素调用 f , 将结果作为列表返回
- (filter f s): 对列表s的每个元素调用 f, 收集返回值是true(#t)的元素为一个新列表返回
- (apply f s): 将列表s作为参数传入f

```
(filter list? '(5 (6 7) 8 (9))) ; 括号有点字面量值的意思
((6 7) (9))

(apply + '(1 2 3 4))
10
```

### 4. 符号数据 Symbolic data

Symbolic 就是符号、标识符，符号在程序中一般指向值，如何指向符号本身？Scheme 一大强项是可以把任意符号作为数据对待，在一个符号前加一个英文的单引号，就可以把这个符号变成值
```
(define a 1)
(define b 2)

(list a b) ;; 得到一个 1 和 2 的list
(1 2)

(list 'a 'b) ;; 得到一个 a 和 b 符号的list
```

Scheme 中，任何不被计算(evaluated)的表达式叫打上引号了(be quoted)，这样的区分和现实生活也吻合，狗是会跑会叫的动物，但“狗”这个字是语言中用来指代狗这种生物的一个语言符号。当用引号括起来的“狗”，我们没有指哪只狗，而是在讨论这个单词本身。
```
(list 'define 'list)
(define list)
```

也可以把整个组合值作为打引号, 得到一个符号的列表:
```
(car '(a b c))
a
(cdr '(b c))
(b c)
```

## 2. Python 中的异常处理 Exceptions

Exceptions(异常)是程序语言中处理错误的一种通用机制，抛出异常(raising an exception)是一种立即中断程序正常执行流的技术，用来报告某个地方出现错误，然后返回给用于处理这种情况的enclosing part of the program. Python 解释器在计算表达式或执行语句时遇到问题就会抛出异常， 程序员可以通过 assert, raise 抛出异常。

### 2.1 抛出异常 raise

语法: `raise <expression>`

<expression> 需为（直接或间接）继承自 BaseException 类的实例对象

```
>>> raise Exception("An error occurred")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
Exception: an error occurred
```

内建的异常类：

- TypeError: 函数传入了错误的参数，或参数类型错误，或参数数量不对
- NameError: 一个名字找不到其值
- KeyError: 在字典中找不到 key
- RecursionError: 递归调用次数超出限制

当抛出一个异常时，Python 解释器不会继续执行当前代码块的语句，除非被 handle，否则会直接返回到 read-eval-print loop, 如果 Python 是通过文件参数启动的 则整个程序会终止， 且解释器会打印一个栈追踪信息(stack backtrace), 描述触发异常时的函数调用信息。File "<stdin>" 表示这个异常是用户在交互式会话中抛出的，而不是在文件的代码中。

### 2.2 处理异常 try 语句

用闭合(enclosing)的 try 语句来捕获异常，语法:

```
try:
	<try suite>
except <exception class> as <name>:
	<except suite>
...
```

执行 try 语句时会立即执行 <try suite>, 执行过程中，如果有异常抛出，且没被处理，并且抛出的异常对象继承自 <exception class>，则执行 <except suite>，且将异常对象绑定给 <name>，，它只能在<except suite>中访问。

在 try 语句中调用函数抛出异常也会捕获:

```
>>> def invert(x):
        result = 1/x  # Raises a ZeroDivisionError if x is 0
        print('Never printed if x is 0')
        return result
>>> def invert_safe(x):
        try:
            return invert(x)
        except ZeroDivisionError as e:
            return str(e)
>>> invert_safe(2)
Never printed if x is 0
0.5
>>> invert_safe(0)
'division by zero'
```

try 语句常用于处理用户输入或从网络接到的数据， 如果其类型不对， Python解释器抛出异常， 代码中要捕获异常

### 2.3 异常对象

异常对象有属性，自定义异常类可以添加更多属性：

```
>>> class IterImproveError(Exception):
        def __init__(self, last_guess):
            self.last_guess = last_guess

>>> def improve(update, done, guess=1, max_updates=1000):
        k = 0
        try:
            while not done(guess) and k < max_updates:
                guess = update(guess)
                k = k + 1
            return guess
        except ValueError:
            raise IterImproveError(guess)

>>> def find_zero(f, guess=1):
        def done(x):
            return f(x) == 0
        try:
            return improve(newton_update(f), done, guess)
        except IterImproveError as e:
            return e.last_guess
			
>>> from math import sqrt
>>> find_zero(lambda x: 2*x*x + sqrt(x))
-0.030211203830201594
```

在计算 `2*(x^2) + √x` 时，如果x传入负数，解释器会抛出 ValueError 异常，后续会进入程序定义的异常处理

## 3. 有组合能力的编程语言的解释器

解释器：解释并执行输入的程序
编译器：把一门语言的程序编译到另一门语言的程序

现在语言大多混合两种做法，Python 代码在执行的时候，实际上会先编译成 Python 字节码，比如：

```
from dis import dis

def square(x):
	return x * x

# 输出编译后的字节码
>>> dis(square)
  2           0 LOAD_FAST                0 (x)
              2 LOAD_FAST                0 (x)
              4 BINARY_MULTIPLY
              6 RETURN_VALUE
```

开始进入用一门编程语言(Python)实现另一个门编程语言的过程，即编写解释器。 一门编程语言的解释器本质上是一个函数， 调用它并传入语言的表达式时， 会执行计算那个表达式所需要的行为。

这部分实现一个 Scheme Calculator 解释器，包含少量的 Scheme 语法，之后会开发 Scheme 解释器的简版，开发出来的解释器支持执行通用的 Scheme 程序，采用和 Python 一样的计算环境模型。

### 1. Scheme 语法计算器功能定义

实现的功能: Scheme 语法计算器是一个表达式语言， 用来计算数学的加、减、乘、除，计算器支持 Scheme 的调用表达式和操作符： 

```
> (+ 1 2 3 4)
10
> (+)
0
> (* 1 2 3 4)
24
> (*)
1
```

- 加、乘操作支持任意数量的参数
- 减号(-) 支持两种行为: 只传1个参数，对参数取反；传2个及以上参数，则从第一个参数中减去剩下参数的和
- 除号(/) 的行为类似减法: 只传1个参数，用1除以这个参数；传2个及以上参数， 用第一个参数除以剩下参数的积
- 调用表达式: 先计算操作数表达式，再把结果作为参数传入操作符表达式调用

开始用 Python 实现这个解释器，它是个 Python 程序，接收字符串行， 返回按照计算器逻辑执行表达式后的结果，如果输入的表达式格式有误，则抛出异常。

### 2. 表达式树

解释器是把表达式作为数据进行处理的程序，实现解释器时要像操作数据一样操作表达式。

- 表达式是树形结构：计算一个表达式，可能要继续计算它的子表达式，这些子表达式， 形成树的分支，如图所示：

![expression_tree](./images/expression_tree.png)

- 用 Scheme 列表可以表示树结构：Scheme 列表就是单向链表结构, 由节点实现, 节点在 Scheme 中叫 Pair, 一个 Pair 包含两个属性(first, rest), first 可以是任何值，rest 必须是 Pair, 如果 first 也是 Pair, 就构成了树。整个过程就是计算器读入输入的表达式做词法解析，将它们转为用嵌套 Pair 实例组成的表达式树 (涉及到解析表达式)，然后计算表达式树得到结果 (涉及计算器计算)。
- 用 Scheme 列表实现表达式的结构: 一个调用表达式是一个列表，第一个元素是操作符，后续跟 0 到多个操作数表达式，如：

```
(* 3 4)
;; 用列表实现是
Pair('*', Pair(3, Pair(4, nil)))

;; 输入 (* 3 4) 输出嵌套的 Pair 列表，就是 scheme_reader 做的事 
```

- 最基本的表达式是单个数据或字符串：一个 int, 一个 float 或一个操作符符号， 调用表达式是基本表达式的组合

在 Python 中实现一个 Pair 类和 nil 类，nil 是个单例，Pair 类和 nil 对象是 Scheme 中的值在 Python 中的表示，它们用 repr 字符串表示在 Python 的形式，用 str 字符串表示 Scheme 中的形式

```
>>> s = Pair(1, Pair(2, nil))
>>> s
Pair(1, Pair(2, nil))
>>> print(s)
(1 2)

>>> expr = Pair('+', Pair(Pair('*', Pair(3, Pair(4, nil))), Pair(5, nil)))
>>> print(expr)
(+ (* 3 4) 5)
>>> print(expr.second.first)
(* 3 4)
>>> expr.second.first.second.first
3
```

### 3. 解析表达式

解析是从原始文本输入中生成表达式树的过程，解析器由两个组成部分：一个词法分析器 (lexical analyzer)、一个语法分析器(syntactic analyzer)。 首先由词法分析器将输入字符串分割成最小语法单元 tokens，token 是一个个的 name, symbol 等。其次， 由语法分析器从 token 序列中构建出表达式树， 词法分析器的输出是语法分析器的输入。

![parser](./images/parser.png)

**词法分析器**

又叫 tokenizer, 将输入的字符串转为 token 序列，Scheme token 的区分符有空格、括号、点和单引号，被区分的(delimiters)是 token, 如 symbol, numerals. 词法分析器读入一行，一个字符接一个字符分析，验证符号和数字的格式是否正确。如果数字是多个字符(eg., 2.3) 词法分析器也能正确识别，并将其转为数字类型

```
>>> tokenize_line('(+ 1 (* 2.3 45))') # 输出token序列
['(', '+', 1, '(', '*', 2.3, 45, ')', ')']
```

词法分析是个迭代的过程，可独立应用于输入程序的每一行。

**语法分析器**

语法分析器解析 token 序列转换成底层编程语言能理解的数据结构， 一般是树结构， 语法分析是个树递归的过程， 同时要考虑到一个表达式可能跨行的问题。语法分析是个树递归过程是因为分析 token 序列经常涉及到分析这些 token 的子序列，子序列是一个表达式树中的一个分支(如 操作数), 语法分析器递归生成的层级结构由执行器(evaluator)消费。

语法分析器由 `scheme_read` 函数实现，它读入一个 Buffer 实例为参数，从 Buffer 实例中访问 token 序列, Buffer 在 buffer 模块中定义，从跨行的文本中收集 token 保存到一个对象中供后续分析语法。

```
>>> lines = ['(+ 1', '   (* 2.3 45))'] # 跨行的文本
>>> expression = scheme_read(Buffer(tokenize_lines(lines)))
>>> expression
Pair('+', Pair(1, Pair(Pair('*', Pair(2.3, Pair(45, nil))), nil)))
>>> print(expression)
(+ 1 (* 2.3 45))
```

tokenize_lines 函数返回一个map, `['(+ 1', '   (* 2.3 45))']` 生成的 map 迭代出如下值:
```
['(', '+', 1]
['(', '*', 2.3, 45, ')', ')']
```

scheme_read 首先做一些 base case 检查，然后通过 buffer 读一个字符，每遇到一个 `(` token，就调用 read_tail，因为 `(` 表示调用表达式的开始，我们用 list 表示一个表达式，也就意味着要创建一个 list 了。read_tail 接收 buffer 对象，返回 Pair 组成的列表。

留了一个练习：解析 dotted list 和 quoted forms

**执行器 Calculator Evaluation**

负责执行解析后的表达式， 得出结果，由 calc_eval 函数实现，它接收一个表达式，返回表达式的值。 计算器项目中表达式只有两种合法形式的表达式：数字和调用表达式，调用表达式是由 Pair 实例表示的 Scheme 列表。数字的计算结果就是它本身，可直接返回，调用表达式涉及到函数调用。

```
def calc_eval(exp):
    if type(exp) in (int, float):
        return simplify(exp)
    elif isinstance(exp, Pair):
        arguments = exp.second.map(calc_eval)
        return simplify(calc_apply(exp.first, arguments))
    else:
        raise TypeError(str(exp) + ' is not a number or call expression')
```

calc_eval 递归地算出每个表达式的参数的值，然后把参数传入 calc_apply 执行实际计算, 下面的每个分支执行计算器的一种操作符

```
def calc_apply(operator, args):
	"""Apply the named operator to a list of args."""
	if not isinstance(operator, str):
		raise TypeError(str(operator) + ' is not a symbol')
	if operator == '+':
		return reduce(add, args, 0)
	elif operator == '-':
		if len(args) == 0:
			raise TypeError(operator + ' requires at least 1 argument')
		elif len(args) == 1:
			return -args.first
		else:
			return reduce(sub, args.second, args.first)
	elif operator == '*':
		return reduce(mul, args, 1)
	elif operator == '/':
		if len(args) == 0:
			raise TypeError(operator + ' requires at least 1 argument')
		elif len(args) == 1:
			return 1/args.first
		else:
			return reduce(truediv, args.second, args.first)
	else:
		raise TypeError(operator + ' is an unknown operator')
```

calc_eval 展示了如何根据表达式的不同类型(type) 来执行(dispatching)不同处理， 这里表达式的类型只有两种：数字和 Pair 实例。通用编程语言还要考虑字符串、布尔值等的处理。

**Read-eval-print loops REPL 输入-执行-打印循环**

REPL(read-eval-print loop) 讲的是解释器常见的交互方式，用户输入一个表达式， 解释器计算， 然后输出结果， 这样不断循环。 Python 的交互式会话就是一个 REPL。 REPL 的实现与解释器的逻辑独立， 其主要功能是，调用 buffer_input 读入输入，调用 scheme_read 构建表达式，然后调用 calc_eval 执行表达式：

```
def read_eval_print_loop():
    """Run a read-eval-print loop for Calculator."""
    while True:
        try:
            src = buffer_input()
            while src.more_on_line:
                expression = scheme_read(src)
                print(calc_eval(expression))
        except (SyntaxError, TypeError, ValueError, ZeroDivisionError) as err:
            print(type(err).__name__ + ':', err)
        except (KeyboardInterrupt, EOFError):  # <Control>-D, etc.
            print('Calculation completed.')
            return
```

## 4. 解释器

上面实现的计算器有嵌套表达式的计算能力，但没有抽象能力，比如定义一个新操作符、给值赋予名称等，现在来实现通用编程语言对抽象的支持：值与名称的绑定以及定义新操作符。

### 4.1 Scheme 解释器的架构

Scheme解释器的架构部分与上面的计算器相同，有一个解析器产生表达式，一个执行器计算表达式，执行器的入参如果是调用表达式，则调用函数，传入对应的参数。不同的是Scheme有特殊式，支持用户定义函数，以及对执行计算的环境模型(environment model)的实现。

如图:

![structure_of_an_interpreter](./images/structure_of_an_interpreter.png)

**解析器部分**

目前的 scheme_reader, scheme_tokens 已经可以解析部分合法的 Scheme 表达式， 还需添加的功能是， 使它支持引用语法和点列表(dotted lists)的解析，如:

```
>>> read_line("(car '(1 . 2))")
Pair('car', Pair(Pair('quote', Pair(Pair(1, 2), nil)), nil))
```

**执行器部分**

Scheme 一次执行一个表达式，其执行器的框架在项目的 scheme.py 中有定义，其中从 scheme_read 读出来的表达式会传入 scheme_eval 函数，在当前的 env 环境中执行表达式 expr.

scheme_eval 根据不同形式的表达式执行不同的计算，表达式形式有：基本值、特殊式和调用表达式， 形式由第一个元素决定，简化的实现如下，省略了错误处理和特殊式处理：
	- 标识符绑定到值保存在当前环境中
	- 字面值直接返回
	- 剩下的都用 Scheme 列表表示，包括 if 表达式、lambda 表达式、define 表达式以及调用表达式

```
>>> def scheme_eval(expr, env):
        """Evaluate Scheme expression expr in environment env."""
        if scheme_symbolp(expr):
            return env[expr]
        elif scheme_atomp(expr):
            return expr
        first, rest = expr.first, expr.second
        if first == "lambda":
            return do_lambda_form(rest, env)
        elif first == "define":
            do_define_form(rest, env)
            return None
        else:
            procedure = scheme_eval(first, env)
            args = rest.map(lambda operand: scheme_eval(operand, env))
            return scheme_apply(procedure, args, env)
```

- Quotation 的计算: `quote` 特殊式会计算出一个表达式本身，表达式不会再计算
	- (quote <expression>), 如 (quote (+ 1 2)) 计算为一个三个元素的 Scheme 列表表示(+ 1 2)， 而不是 3

**流程调用**

scheme_apply 是个比计算器中的 calc_apply 更通用的流程执行函数，它有两个类型的参数： PrimtiveProcedure 或 LambdaProcedure:
	- PrimtiveProcedure: 在 Python 中实现，有一个实例属性 fn 是个 Python 函数，它可能会访问当前的环境, 
	- LambdaProcedure: 在 Scheme 中实现，有一个 body 属性，值是 Scheme 表达式。每次调用流程时就执行表达式。要将流程应用到一个参数列表时，会在一个新环境中执行 body 表达式，为了构建新环境，会创建一个新 frame，将实参绑定给形参，然后将 scheme 添加到环境。body 表达式由 scheme_eval 来执行。

**Eval/apply recursion**

Evaluation: 计算，计算表达式
Application: 调用、执行，执行函数（对参数套用流程）

Evaluation is defined in terms of application and application is defined in terms of evaluation.

实现执行过程的两个函数 scheme_eval 和 scheme_apply 是互相递归调用的， 遇到调用表达式时的执行就要调用函数，调用函数过程中需要把操作数计算为表达式，以及执行用户定义流程的 body, 常见的解释器都有这种互相递归的过程。

递归过程终止于遇到语言的基本值，计算过程的 base case 就是计算一个基本值表达式， 有些不带递归调用的特殊式也时 base case。函数调用的一个 base case 是调用一个基本过程(内建函数?)， 解释器执行过程的核心就在于此：一个 eval 函数处理表达式类型，一个 apply 函数处理函数和它们的参数， 两个函数互相递归。

### 4.2 环境

我们用 Frame 类实现环境的机制，每个 Frame 实例表示一个环境， 属性 bindings 是个字典，  保存标识符和值的绑定，parent 保存创建它的 frame, global frame 的 parent 是 None。

Bindings 不提供直接访问，只通过两个 Frame 方法: lookup 和 define 访问， lookup 实现了根据词法作用域查找值的环境模型计算过程，拿标识符匹配当前 frame 的 bindings, 找到值了就返回, 没有找 parent frame 的 bindings. define 函数用于在当前 frame 中将值绑定给一个标识符。

```
(define (factorial n)
  (if (= n 0) 1 (* n (factorial (- n 1)))))
(factorial 5)
120
```

以上 Scheme 代码，第一个表达式是 define 特殊式，由 do_define_form 函数实现，过程是:
	1. 检查表达式是否是合法的 Scheme 列表，且define后至少要跟两个元素
	2. 解析第一个元素（Pair对象），获取函数名 factorial 和参数列表 list(n)
	3. 用形参、body 和 parent frame 创建一个 LambdaProcedure
	4. 在当前环境的第一个frame中，将 factorial 标识符绑定给 3 创建的函数，上面代码的环境是全局环境
	
第二个表达式是调用表达式，传给 scheme_apply 的 procedure 是刚刚创建名叫 factorial 的 LambdaProcedure, args 是只有一个元素的列表 (5)。此时需要在 global frame 上创建一个新 frame, 其中 n 标识符绑定值 5, 然后执行 factorial 的 body 表达式，并返回其值。

### 4.3 程序作为数据

**一个 Scheme 表达式就是一个 Scheme 列表**

Scheme 程序由表达式组成，表达式分两种：
	- 基本表达式: 2, 3.3, true, +, quotient
	- 组合表达式: 即调用表达式, (quotient 10 2) (not true)

组合表达式可用内建的 Scheme 列表表示:
```
; 创建了一个 scheme 列表
scm> (list 'quotient 10 2)
(quotient 10 2)

; 用内建的 eval 函数执行列表入参，就会列表表示的表达式, 产生结果!
scm> (eval (list 'quotient 10 2))
2
```

一个更广泛的结论是：如果想写一个程序能生成 Scheme 代码, 创建对应的列表就行，以计算阶乘的程序为例:

```
(define (fact n)
  (if (= n 0) 1 (* n (fact (- n 1)))))
  
scm> (fact 5)
120
```

定义一个 fact 阶乘函数，然后调用 (fact 5) 计算 5 的阶乘，得到结果120, 现在, 写一个能够生成计算阶乘的表达式的函数, 这个**函数返回一个列表**, 用 eval 执行这个列表后，能计算出阶乘：

```
(define (fact-exp n)
  (if (= n 0) 1 (list '* n (fact-exp (- n 1)))))

; 现在执行这个函数生成的是计算阶乘的表达式！
scm> (fact-exp 5)
(* 5 (* 4 (* 3 (* 2 (* 1 1)))))

; 用 eval 调用这个表达式才会算出阶乘的值
scm> (eval (fact-exp 5))
120
```

再如计算斐波纳挈数列的例子, 这是计算斐波纳挈数的函数
```
(define (fib n)
  (if (<= n 1) n (+ (fib (- n 2)) (fib (- n 1)))))
```

现在写一个生成能够计算斐波纳挈数的表达式的函数， 表达式是列表， 列表记录了要执行什么计算才能得到某个斐波纳挈数，也就是要写一个能够生成列表的函数:
```
(define (fib-exp n)
  (if (<= n 1) n (+ (fib (- n 2)) (fib (- n 1)))))
```

从上面的例子看到，Scheme 代码由一系列的括号包含的符号组成，语法非常简单，因此可以写一个程序来生成这些括号、符号

**反引号和逗号语法**

quote 一个表达式其实有两种方法:

- 单引号: '(a b) => (a b)
- 反引号: `(a b) => (a b)

不同之处在于，如果反引号和逗号连用，逗号及后面的表达式会正常计算, 用这个技术可以创建一部分是 quoted, 一部分是算好的值的表达式，常用语生成 Scheme 表达式

- 单引号: '(a ,(+ b 1)) => (a (unquote (+ b 1)))
- 反引号: `(a ,(+ b 1)) => (a 5)

比如，写一个动态生成 lambda 表达式的函数

(define (make-add-procedure n) `(lambda (d) (+ d ,n)))

(make-add-procedure 2) => 得到一个列表: (lambda (d) (+ d 2))

**举例：将特定功能函数变为通用函数**

特定功能函数1：计算比 10 小的偶数的平方之和，从 2 开始

```
(begin
  (define (f x total)
    (if (< x 10) (f (+ x 2) (+ total (* x x))) total ))
  (f 2 0))
```

特定功能函数2：计算平方后比50小的整数的和，从 1 开始

```
(begin
  (define (f x total) 
    (if (< (* x x) 50) (f (+ x 1) (+ total x))))
  (f 1 0))
```

通用函数: 抽出上面两个函数中的可变部分, 从x开始(initial-x), 结束条件(condition), 累加什么给x(add-to-x), x 如何更新(update-x)。

把特定函数转为通用函数的做法，定义通用函数的函数签名，取一个特定函数作为函数体，在函数体前加反引号，使函数体全变为字面字符，然后用函数签名中的形参，替换函数体中的特定的值, 注意，形参前要加逗号以取消其 quoted, 如果不加逗号，最终生成的函数体中的值就是字面上的 initital-x, condition 等等，以下是转换后的通用函数 sum-while

```
(define (sum-while initial-x condition  add-to-x update-x)
	;    sum-while 1         '(< (* x x) 50) 'x  '(+ x 1)
	`(begin
		(define (f x total) 
		(if ,condition (f ,update-x (+ total ,add-to-x)) total))
		(f ,initial-x 0)))


scm> (sum-while 1 '(< (* x x) 50) 'x  '(+ x 1))
(begin (define f (x total) (if (< (* x x) 50) (f (+ x 1) (+ total x)) total)) (f 1 0))

scm> (define result (sum-while 1 '(< (* x x) 50) 'x  '(+ x 1)))
result
scm> result
(begin (define f (x total) (if (< (* x x) 50) (f (+ x 1) (+ total x)) total)) (f 1 0))

; result 是个列表
scm> (car result)
define
```

---
Programs as Data 教材内容笔记：

下面用一个类比来说明一个能执行 Scheme 表达式的程序是什么样。假设一段程序是一个机器的功能描述(a description of an abstract machine)，比如计算阶乘的程序用 Scheme 写是:

```
(define (factorial n)
	(if (= n 0) 1 (* n (factorial (- n 1)))))
```

用 Python 写是:

```
>>> def factorial(n):
	return 1 if n == 1 else n * factorial(n - 1)
```

我们把这段程序看作一个机器的描述(图纸)，这个包含减法、乘法、检测是否相同、一个 switch 等功能部件， 且它还包含了另一个 factorial 机器(一个 factorial 机器始终包含另一个 factorial 机器，它是无穷的！), 下图说明机器的各部分如何联系在一起:

![factorial_machine](./images/factorial_machine.png)

现在，我们把 Scheme 解释器也当作一个机器，一个特殊的机器，对它输入的另一个机器的描述，接收输入后， 它做一些内部处理， 然后它模拟出了输入的机器描述的功能， 即我们对它输入阶乘的定义， 它就能实际算出某个数的阶乘来。

从这个角度看，Scheme 解释器是个通用机器，当给它输入其他 Scheme 程序(描述)时，它就模拟出程序的功能。 它充当程序语言及其程序语言所操作的数据对象之间的桥梁。当用户对 Scheme 解释器输入一个 Scheme 表达式， 从用户的角度看，输入的表达式如 (+ 2 2) 是程序语言的一部分，交给解释器执行；但从 Scheme 解释器的角度，表达式只不过是字符组成的一句话，解释器根据预先定义好的规则处理它。

用户写的程序就是解释器的数据，在程序语言中也可以体会这一点，Scheme 中的 run 函数， 用来手动将表达式作为数据对象执行，Python 中的 eval 函数用来执行 Python 表达式，exec 函数用来执行 Python 语句，以下两个写法的效果是一致的:
```
>>> eval('2+2')
4

# and

>>> 2+2
4
```

动态编程语言的一大重要特性就是将计算表达式作为整个计算过程中的一部分， Scheme 更是少有的将这一特性广泛运用的语言。

## 5. Scheme 解释器项目

编译器的核心是 scheme_eval, 它是个树状递归函数, 即当 scheme_eval 调用开始, 后续就会展开更多对 scheme_eval 的递归调用。代码实现见项目目录 "./scheme"，这里提一下尾递归优化：

解释器每遇到一次递归调用就创建一个栈帧，栈帧保存当前的执行环境，有一种递归形式是递归调用是函数中最后一个操作，函数在调用自身后不执行任何其他计算，这种形式叫尾递归，计算阶乘: fact(n):
	- 普通递归: `return n * factorial(n-1)` (乘法是最后操作)
	- 尾递归: `return factorial(n-1, n * accumulator)` (递归调用是最后操作，结果累积在参数中)

遇到尾递归函数，编译器可以进行优化，减少栈溢出风险，尾递归优化的过程是将递归转换为循环，用 Python 示例:

```
@count_frames
def thunk_fact(n, so_far=1):
    def thunk():
        if n == 0:
            return so_far
        return thunk_fact(n-1, so_far * n)
    return thunk

@count_frames
def new_fact(n):
    value = thunk_fact(n)
    while callable(value):
        value = value()
    return value
	
new_fact(3)

print('thunk_fact', thunk_fact.max_count) # 只有1次，说明栈帧被重用
```

执行步骤如下图:

![thunk_detailed](./images/thunk_detailed.gif)

## 6. Macros

Macros 是可在程序的一段源代码执行之间，对它进行处理的操作， 它时 Scheme 的一个特性， 允许编程者定义新的特殊式，发明语言层面的新特性。像 Lisp 这样的语言中定义 Macros 比较容易， 因为 Lisp 代码本身就是列表结构的数据。Macro 接受表达式为参数，返回一个表达式。

`define-macro` 特殊式可以让编程者对代码本身做修改(元编程？)， 比如：

```
; 定义一个 Macro twice, 对传入的表达式执行两次
(define-macro (twice expr)
	(list 'begin expr expr))

; 使用 Macro
> (twice (print 2))
```

macro 调用表达式的计算过程：
	1. 计算操作符，得到一个 macro
	2. 把未计算的操作数表达式(本质是个列表)绑定给形式参数， 计算 macro 表达式的 body，返回表达式如 `(begin (print 2) (print 2))`, 
	3. 计算从 macro 表达式返回的表达式 

macro 用法举例1，写一个 check, 打印出没有通过时的表达式是什么，注意，如果把check定义成函数， 没通过时，我们只能在函数中得到没通过的值，而不是表达式本身。
```
(define-macro (check expr)
	(list 'if expr ''passed
		   (list 'quote (list 'failed: expr))))
		   
> (define x -2)
> (check (> x 0))
(failed: (> x 0))
```

例2：Scheme 中没有 for 语句， 可以定义个 for macro 来实现依次对列表中的元素执行某个操作：

```
> (for x '(2 3 4 5) (* x x))
(4 9 16 25)
```

先定义一个 map 函数:
```
(define (map fn vals)
	(if (null? vals) ()
	    (cons (fn (car vals))
              (map fn (cdr vals)))))

; 直接使用map实现上述功能是
> (map (lambda (x) (* x x)) '(2 3 4 5))
```

然后可以定义 for macro：

```
(define-macro (for sym vals expr)
	; lambda 后面不直接写 sym, 而是 (list sym), 因为其语法规定了参数是个列表
  (list 'map (list 'lambda (list sym) expr) vals))
```

例3: 给 Scheme 定义个 switch macro, 实现编程语言中 switch 语句的功能。 switch 接收两个参数， 第一个 `expr` 是个表达式， 第二个参数 `cases` 是 pair 组成的列表，每个 pair 的第一个元素是一个基本值， 第二个元素是一个表达式。switch 使用方式如下：

```
scm> (switch (+ 1 1) ((1 (print 'a))
                      (2 (print 'b))
                      (3 (print 'c))))
b
```

实现思路：Scheme 中只有 cond 特殊式能实现类似的逻辑，所以定义这个宏主要工作是把输入的表达式，转成包含 cond 的表达式，执行表达式后实现 switch 功能，比如对上面的例子，需要生成的表达式是：

```
(let ((val (+ 1 1)))
     (cond ((equal? val 1) (print 'a))
           ((equal? val 2) (print 'b))
           ((equal? val 3) (print 'c))))
```

以下是 switch 宏的定义:

```
(define-macro (switch expr cases)
    `(let ((val ,expr))
	  ,(cons
	    `cond
	    (map (lambda (case) (cons
	           `(equal? val ,(car case))
		       (cdr case)))
		     cases)))
)
```

定义一个 macro 先用一般表达式(如函数表达式)写出想要的过程， 然后把这个过程转成一个表达式。重点是需**分清哪些表达式是在定义 macro 需要计算的，哪些表达式是在执行这个 macro 需要计算的**，区分这两者不容易， 需要在两个抽象层次来回跳跃， 往往不能一次写成功，需要借助测试修改几次才成。

- √ textbook ch3.1, 3.2(2026.1.6)
- √ scheme video(2026.1.6)
- √ lab09: Scheme(2026.1.7，Scheme中的括号看得头昏眼花)
- √ hw07: Scheme(2026.1.10)
- √ scheme lists video(1.11 最后一个视频演示如何求一个list的所有和是偶数的子集)
- √ disc09: Scheme, Scheme Lists(1.11)
- √ textbook: ch3.3, 3.4(1.12)
- √ hw08: Scheme Lists(1.13)
	- 构建Scheme 列表时尽量用 cons，不用 append，前者 O(1), 后者O(n)
- √ testbook ch3.5(1.15)
- √ video: Calculator(1.16)
- √ video: Interpreters(1.17)
- √ lab10: Interpreters(1.18)
- √ Disc10: Interpreters(1.19)
- √ video: Programs as Data
- √ project: Scheme
	- √ Part1 Evaluator(1.21)
	- √ Part2 Procedures(1.21 花下午时间，基本一次就通过了测试)
	- √ Part3 Special Forms(1.22 if, and, or, cond 特殊式的实现), 课程要求的 Scheme 解释器实现已完成！
	- √ Part 4 Write some Scheme(1.23)
- √ videos: Macros(1.24)
- √ hw09: Programs as Data, Macros(1.24)
- √ lab11: Programs as Data, Macros(1.26)
- √ Disc11: Macros(1.26, Scheme session 完结，20天)