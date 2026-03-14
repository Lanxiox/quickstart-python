# 第1章 数据类型 

## 0 类型

number：int, float, complex

序列类型：list, tuple, range

文本序列类型:：str

集合类型：set

映射类型：dict

## 1.1 number类型 

### 1.1.1 int

### 1.1.2 float

### 1.1.3 complex



## 1.2 列表

序列是 Python 中最基本的数据结构。序列中的每个值都有对应的位置值，称为索引，第一个索引为0，以此类推。

list是python中最常用的序列数据类型，被称为列表。列表中的数据项不需要有相同的类型，创建它只需要用逗号分隔，将不同的数据项用方括号括起来。

### 1.2.1 列表的操作

| Python 表达式                         | 结果                         | 描述                 |
| :------------------------------------ | :--------------------------- | :------------------- |
| len([1, 2, 3])                        | 3                            | 长度                 |
| [1, 2, 3] + [4, 5, 6]                 | [1, 2, 3, 4, 5, 6]           | 组合                 |
| ['Hi!'] * 4                           | ['Hi!', 'Hi!', 'Hi!', 'Hi!'] | 重复                 |
| 3 in [1, 2, 3]                        | True                         | 元素是否存在于列表中 |
| for x in [1, 2, 3]: print(x, end=" ") | 1 2 3                        | 迭代                 |

### 1.2.2 列表的切片与拼接

| Python 表达式 | 结果                 | 描述                                               |
| :------------ | :------------------- | :------------------------------------------------- |
| L[2]          | 'Taobao'             | 读取第三个元素                                     |
| L[-2]         | 'Runoob'             | 从右侧开始读取倒数第二个元素: count from the right |
| L[1:]         | ['Runoob', 'Taobao'] | 输出从第二个元素开始后的所有元素                   |

```python
>>> squares = [1, 4, 9, 16, 25]
>>> squares += [36, 49, 64, 81, 100]
>>> squares
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

### 1.2.3 列表推导式

列表推导式创建列表的方式更简洁。常见的用法为，对序列或可迭代对象中的每个元素应用某种操作，用生成的结果创建新的列表；或用满足特定条件的元素创建子序列。

列表推导式的方括号内可以包含以下内容：一个表达式，后面为一个 `for` 子句，然后，是零个或多个 `for` 或 `if` 子句。结果是由表达式依据 `for` 和 `if` 子句求值计算而得出一个新列表。 

```python
squares = list(map(lambda x: x**2, range(10)))
squares = [x**2 for x in range(10)]
[(x, y) for x in [1,2,3] for y in [3,1,4] if x != y]
```

### 1.2.4 嵌套列表

嵌套列表即在列表中创建其他列表。

```python
>>> a = ['a', 'b', 'c']
>>> n = [1, 2, 3]
>>> x = [a, n]
>>> x
[['a', 'b', 'c'], [1, 2, 3]]
>>> x[0]
['a', 'b', 'c']
>>> x[0][1]
'b'
```

列表推导式中的初始表达式可以是任何表达式，甚至可以是另一个列表推导式。

下面这个 3x4 矩阵，由 3 个长度为 4 的列表组成：

```
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
]
```

下面的列表推导式可以转置行列：

```
[[row[i] for row in matrix] for i in range(4)]
[[1, 5, 9], [2, 6, 10], [3, 7, 11], [4, 8, 12]]
```





## 1.3 元组





## 1.4 字符串

python对文本进行操作的时候是使用str对象，也称为字符串。字符串是不可变（不可以修改）的序列类型，包括字符，单词，句子等文本数据。有多重写法：单引号，双引号，三引号。单引号中允许包括双引号，双引号中允许嵌入单引号。使用三重引号（三重单引号，三重双引号）的字符可以跨越多行。

![image-20260314162859672](/Users/lanxiox/Library/Application Support/typora-user-images/image-20260314162859672.png)

### 1.4.1 字符串的索引、切片

字符串支持 *索引* （下标访问），第一个字符的索引是 0。单字符没有专用的类型，就是长度为1的字符串。索引还支持负数，用负数索引时，从右边开始计数。需要注意的是0和-0是一样的，所以负数索引从右边开始计数。

Python 字符串不能修改，是 [immutable](https://docs.python.org/zh-cn/3/glossary.html#term-immutable) 的。因此，为字符串中某个索引位置赋值会报错。

![image-20260314165156299](/Users/lanxiox/Library/Application Support/typora-user-images/image-20260314165156299.png)

除了索引操作，还支持 *切片*。索引用来获取单个字符，而 *切片* 允许你获取子字符串。切片索引的默认值很有用；省略开始索引时，默认值为 0，省略结束索引时，默认为到字符串的结尾。注意，输出结果包含切片开始，但不包含切片结束，即左开右闭区间。因此，`s[:i] + s[i:]` 总是等于 `s`。

![image-20260314165231991](/Users/lanxiox/Library/Application Support/typora-user-images/image-20260314165231991.png)

![image-20260314165247435](/Users/lanxiox/Library/Application Support/typora-user-images/image-20260314165247435.png)

**补充理解：**

![image-20260314164924056](/Users/lanxiox/Library/Application Support/typora-user-images/image-20260314164924056.png)





### 1.4.2 转义序列

文本内容里如果要表示引号本身，需要对它进行“转义”，即在前面加上一个`\`。或者也可以使用不同类型的引号区分。

![image-20260314163307212](/Users/lanxiox/Library/Application Support/typora-user-images/image-20260314163307212.png)

如果不想被前置`\` 的赋值转义成特殊字符，可以使用原始字符串，需要在引号前添加字符串前缀r。

![image-20260314163110977](/Users/lanxiox/Library/Application Support/typora-user-images/image-20260314163110977.png)





### 1.4.3 格式化字符串

格式化字符串可以被称为f-字符串，在引号前添加字符串前缀f，包含有花括号`{}`标记的替换字段，替换字段可能包含在运行时要被求值的表达式。

![image-20260314164036726](/Users/lanxiox/Library/Application Support/typora-user-images/image-20260314164036726.png)

除了使用字符串前缀f，还可以使用str.format()方法，调用此方法时{}中的替换字段可以是一个位置参数的数字索引，也可以是一个关键字的参数的名称。

![image-20260314164329316](/Users/lanxiox/Library/Application Support/typora-user-images/image-20260314164329316.png)



## 1.5 集合

## 1.6 字典

## 1.7 通用序列操作

| 运算               | 结果：                                                    | 备注   |
| :----------------- | :-------------------------------------------------------- | :----- |
| `x in s`           | 如果 *s* 中的某项等于 *x* 则结果为 `True`，否则为 `False` | (1)    |
| `x not in s`       | 如果 *s* 中的某项等于 *x* 则结果为 `False`，否则为 `True` | (1)    |
| `s + t`            | *s* 与 *t* 相拼接                                         | (6)(7) |
| `s * n` 或 `n * s` | 相当于 *s* 与自身进行 *n* 次拼接                          | (2)(7) |
| `s[i]`             | *s* 的第 *i* 项，起始为 0                                 | (3)(8) |
| `s[i:j]`           | *s* 从 *i* 到 *j* 的切片                                  | (3)(4) |
| `s[i:j:k]`         | *s* 从 *i* 到 *j* 步长为 *k* 的切片                       | (3)(5) |
| `len(s)`           | *s* 的长度                                                |        |
| `min(s)`           | *s* 的最小项                                              |        |
| `max(s)`           | *s* 的最大项                                              |        |



# 第2章 内置函数

### 1.2.5 列表方法

```python
list.append(x) #在列表末尾添加一项。 类似于 a[len(a):] = [x]。
list.del(num) #删除列表中的元素

list.extend(iterable) #通过添加来自 iterable 的所有项来扩展列表。 类似于 a[len(a):] = iterable。
list.insert(i, x) #在指定位置插入元素。第一个参数是插入元素的索引，因此，a.insert(0, x) 在列表开头插入元素,a.insert(len(a), x) 等同于 a.append(x) 。


list.remove(x) #从列表中删除第一个值为 x 的元素。未找到指定元素时，触发 ValueError 异常。
list.pop([i])
#移除列表中给定位置上的条目，并返回该条目。 如果未指定索引号，则 a.pop() 将移除并返回列表中的最后一个条目。如果列表为空或索引号在列表索引范围之外则会引发 IndexError。
list.clear() #移除列表中的所有项。 类似于 del a[:]。

list.index(x[, start[, end]])
#返回列表中 x 首次出现位置的从零开始的索引。 如无此条目则会引发 ValueError。
#可选参数 start 和 end 是切片符号，用于将搜索限制为列表的特定子序列。

list.count(x) #返回列表中元素 x 出现的次数。
list.sort(*, key=None, reverse=False) #就地排序列表中的元素（要了解自定义排序参数，详见 sorted()）。
list.reverse() #翻转列表中的元素。
list.copy() #返回列表的浅拷贝。 类似于 a[:]。
```

示例：

```python
>>>fruits = ['orange', 'apple', 'pear', 'banana', 'kiwi', 'apple', 'banana']
>>>fruits.count('apple')
2
>>>fruits.index('banana')
3
>>>fruits.index('banana', 4)  # 从 4 号位开始查找下一个 banana
6

>>>fruits.reverse()
>>>fruits
['banana', 'apple', 'kiwi', 'banana', 'pear', 'apple', 'orange']

>>>fruits.append('grape')
>>>fruits
['banana', 'apple', 'kiwi', 'banana', 'pear', 'apple', 'orange', 'grape']

>>>fruits.sort()
>>>fruits
['apple', 'apple', 'banana', 'banana', 'grape', 'kiwi', 'orange', 'pear']
>>>fruits.pop()
'pear'
```

注意到 insert, remove 或 sort 等仅修改列表的方法都不会打印返回值 -- 它们返回默认值 None。 [1] 这是适用于 Python 中所有可变数据结构的设计原则。

### 1.4.4 字符串方法

```python
str.capitalize() #返回字符串的副本，将字符串的首字母大写，其余小写
str.casfold() #返回字符串的副本，将字符串的大小写消除，彻底转为小写
str.center(width:int, fillchar=' ') #返回长度为width的居中字符串，使用指定的fillchar填充空位，默认空格
str.count(sub:str, start, end) #返回子字符串sub在[start,end]范围内非重叠出现的次数。可选参数start、end为切片表示法。
#如果 sub 为空，则返回字符之间的空字符串数，即字符串的长度加一
str.find(sub[, start[, end]]) #返回子字符串 sub 在 s[start:end] 切片内被找到的最小索引。没找到返回-1。
# find() 方法应该只在你需要知道 sub 所在位置时使用。要检查 sub 是否为子字符串，使用 in 操作符，返回ture or false。
str.index(sub[, start[, end]]) #类似于 find()，但在找不到子串时会引发 ValueError。
```

```python
str.isdigit() #如果字符串中的所有字符都是数字，并且至少有一个字符，返回 True，否则返回 False。
str.islower()
str.lower()str.upper()
```

```python
str.join(iterable,/)
str.split(sep=None, maxsplit=-1)
str.replace(old, new, /, count=-1)
```



# 第3章 表达式



# 第4章 简单语句



# 第5章 控制流语句



# 第6章 函数使用