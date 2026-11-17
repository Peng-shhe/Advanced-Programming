# Lecture 09 · Collection Types 集合类型

> 课程：Advanced programming（Zibang Zhang, JNU）
> 课件：Lecture_09_Collection_Types.pptx（共 9 页）

---

## 一、什么是集合类型

Python 自带多种**内置容器（built-in containers）**：

| 容器 | 字面量写法 | 可变性 | 有序性 | 元素唯一 |
| --- | --- | --- | --- | --- |
| `list` 列表 | `[1, 2, 3]` | 可变 | 有序 | 允许重复 |
| `tuple` 元组 | `(1, 2, 3)` | **不可变** | 有序 | 允许重复 |
| `set` 集合 | `{1, 2, 3}` | 可变 | **无序** | **唯一** |
| `frozenset` 冻结集合 | `frozenset(...)` | 不可变 | 无序 | 唯一 |
| `dict` 字典 | `{"a": 1}` | 可变 | 插入有序 | 键唯一 |

补充说明：
- **字符串 `str` 与字节串 `bytes` 也是类序列的集合**（sequence-like collections），支持索引、切片、`len()`、迭代
- 除内置容器外，标准库 **`collections` 模块**提供专用容器类型，用于替代或扩展通用容器：`deque`、`defaultdict`、`Counter`、`OrderedDict`、`ChainMap`、`namedtuple`

## 二、为什么集合类型重要

- 几乎所有**非平凡（non-trivial）的程序**都要存储、取回、组织多个值
- **容器选型直接决定三件事**：正确性（correctness）、性能（performance）、代码清晰度（clarity）
  - 例：需要去重 → 选 `set`，而不是手写循环判断
  - 例：需要按名字快速查值 → 选 `dict`，而不是遍历 `list`
  - 例：数据天然不可改（坐标、数据库行）→ 选 `tuple`，让"不可变"在类型层面表达出来

---

## 三、list 列表

**定义**：有序（ordered）、可变（mutable）的序列，**允许重复元素**。

```python
lst = [20, 40, 60, 80, 100, 120]     # 方括号字面量
lst2 = list('abc')                    # → ['a', 'b', 'c']
lst3 = list(range(3))                 # → [0, 1, 2]
```

**索引与切片**：

```python
lst[0]        # 20        正向索引，从 0 开始
lst[-1]       # 120       反向索引
lst[1:3]      # [40, 60]  切片，左闭右开
lst[0:4]      # [20, 40, 60, 80]
```

**常用方法**：

| 方法 | 作用 |
| --- | --- |
| `append(x)` | 末尾追加**一个**元素 |
| `extend(iterable)` | 末尾追加**多个**元素 |
| `insert(i, x)` | 在下标 i 处插入 |
| `pop([i])` | 删除并返回元素（默认末尾） |
| `remove(x)` | 删除第一个值为 x 的元素 |
| `sort()` | 就地排序 |
| `reverse()` | 就地反转 |

**定位**：list 是**默认的通用容器**——用于**会随时间变化的、有序的**集合。

要诀：索引从 0 开始、切片 `[start:stop]` 不含 stop、`sort`/`reverse` 是**就地修改**（返回 `None`），这与返回新列表的 `sorted()` / `reversed()` 不同。

---

## 四、tuple 元组

**定义**：有序、**不可变（immutable）**的序列，允许重复元素。

**创建方式**：

```python
t1 = (1, 2, 3)          # 圆括号
t2 = 1, 2, 3            # 省略括号，仅用逗号
t3 = tuple([1, 2, 3])   # tuple() 转换
t4 = (1,)               # 单元素元组：必须带尾随逗号！
```

**关键特性**：

| 特性 | 说明 |
| --- | --- |
| 支持索引/切片 | `t[0]`、`t[1:3]` 都可用 |
| 无修改方法 | 没有 `append`/`remove`/`sort` 等 |
| **可哈希（hashable）** | 当所有元素都可哈希时，元组可作 **dict 的键**或 **set 的元素** |
| 固定结构记录 | 适合存一个点坐标、一行数据库记录 |
| 多返回值 | 函数返回多个值的本质就是返回元组 |
| 解包赋值 | `a, b = b, a` 交换两变量 |

```python
t = (1, 2, 'Python', tuple(), (42, 'hi'))
t[0]   # 1
t[4]   # (42, 'hi')   嵌套元组

# 解包 / 交换
a, b = 1, 2
a, b = b, a            # a=2, b=1

# 函数多返回值
def min_max(nums):
    return min(nums), max(nums)     # 实际返回一个元组

lo, hi = min_max([3, 1, 4])
```

**易错点**：`(1)` 是**整数 1**，不是元组；`(1,)` 才是单元素元组。

**为什么 list 不能作 dict 键而 tuple 可以**：dict/set 依赖哈希表，键必须可哈希；list 可变，一旦内容变了哈希值就会变，因此 Python 禁止其作为键。

---

## 五、set 集合

**定义**：**无序（unordered）**、可变、元素**唯一且可哈希**的集合。

**创建方式**：

```python
s1 = {1, 2, 3}          # 花括号
s2 = set([1, 2, 2, 3])  # → {1, 2, 3}  自动去重
s3 = set()              # 空集合必须这样写！
# s4 = {}               # ✗ 这是空字典，不是空集合
```

**底层与性能**：由**哈希表（hash table）**支撑，成员判断、插入、删除**平均 O(1)**（list 的成员判断是 O(n)）。

**数学集合运算**：

| 运算 | 运算符 | 方法 | 示例 |
| --- | --- | --- | --- |
| 并集 union | `\|` | `union()` | `{1,2} \| {2,3}` → `{1,2,3}` |
| 交集 intersection | `&` | `intersection()` | `{1,2} & {2,3}` → `{2}` |
| 差集 difference | `-` | `difference()` | `{1,2} - {2,3}` → `{1}` |
| 对称差 symmetric difference | `^` | `symmetric_difference()` | `{1,2} ^ {2,3}` → `{1,3}` |

**常用方法**：

```python
s = {1, 2, 3}
s.add(4)            # 添加
s.discard(2)        # 删除（元素不存在也不报错）
s.remove(1)         # 删除（元素不存在会抛 KeyError）
s.issubset({1, 2, 3, 4})     # 是否为子集
s.issuperset({1, 2})         # 是否为超集
```

**适用场景**：去重、快速存在性检查、集合代数（求并/交/差）。

**限制**：
- **不保留顺序**（不能按下标访问，`s[0]` 报错）
- 元素**必须可哈希** → 不能放 `list` 或 `dict` 进去（可以放 `tuple`、`frozenset`）
- 不可变的对应版本是 **`frozenset`**（可作 dict 键或另一个 set 的元素）

---

## 六、dict 字典

**定义**：从**可哈希的键（key）** 到**任意值（value）** 的可变映射（mapping）。

**创建方式**：

```python
d1 = {"a": 1, "b": 2}                  # 花括号 + 冒号
d2 = dict(a=1, b=2)                    # dict()
d3 = {k: v for k, v in [('a', 1), ('b', 2)]}   # 字典推导式
```

**关键特性**：
- **自 Python 3.7 起，dict 保证按插入顺序（insertion order）遍历**
- 底层是哈希表 → 查找、插入、删除**平均 O(1)**
- **键必须可哈希且唯一**；**值可以是任意对象**

**常用操作**：

```python
d = {"a": 1, "b": 2}

d["a"]                    # 1        按键取值（键不存在 → KeyError）
d.get("z", 0)             # 0        键不存在时返回默认值，不报错
d.setdefault("c", 3)      # 键不存在则设默认值并返回
d.items()                 # dict_items([('a', 1), ('b', 2)])
d.keys()                  # dict_keys(['a', 'b'])
d.values()                # dict_values([1, 2])
del d["a"]                # 删除键
d | {"c": 3}              # 合并（Python 3.9+），返回新字典
```

**dict 与 list 的关系**（课件对比图核心）：

| | dict | list |
| --- | --- | --- |
| 定位方式 | 键（keys）：`'b'`、`'j'` | 下标（indices）：`0`、`1`、`2` |
| 取值 | `d['b']` → `'beauty'` | `lst[0]` → `'beauty'` |
| 语义 | 按**名字**查找 | 按**位置**查找 |

**典型用途**：
- 键值查找（keyed lookup）
- **计数** → 常用 `collections.Counter`
- **分组** → 常用 `collections.defaultdict`
- 缓存（caching）
- 表示 **JSON 风格的结构化数据**（嵌套 dict + list）

```python
from collections import Counter, defaultdict

Counter('hello')                          # Counter({'l': 2, 'h': 1, 'e': 1, 'o': 1})
g = defaultdict(list)
for k, v in [('a', 1), ('b', 2), ('a', 3)]:
    g[k].append(v)                        # {'a': [1, 3], 'b': [2]}
```

---

## 七、四种容器总对比

| 维度 | list | tuple | set | dict |
| --- | --- | --- | --- | --- |
| 字面量 | `[1,2]` | `(1,2)` | `{1,2}` | `{'a':1}` |
| 有序 | ✓ | ✓ | ✗ | ✓（3.7+ 插入序） |
| 可变 | ✓ | ✗ | ✓ | ✓ |
| 允许重复 | ✓ | ✓ | ✗ | 键唯一 |
| 可哈希（能作键） | ✗ | ✓（元素均哈希时） | ✗（frozenset ✓） | ✗ |
| 按下标访问 | ✓ | ✓ | ✗ | ✗（按键） |
| 查找复杂度 | O(n) | O(n) | 平均 O(1) | 平均 O(1) |
| 空值写法 | `[]` | `()` | **`set()`** | `{}` |

**选型口诀**：

```
要按位置、要增删改        → list
要固定结构、要作键、要多返回值 → tuple
要去重、要快速判存在、要集合运算 → set / frozenset
要按名字查值、要计数分组      → dict（Counter / defaultdict）
```

---

## 八、与后续内容的衔接

- **不可变与可哈希的关系**是本讲主线之一：`tuple` 可作键、`list` 不可，`set` 元素必须可哈希——根源都在"哈希值必须稳定"
- **`collections` 模块**的 `Counter` / `defaultdict` / `deque` / `namedtuple` 是对四大内置容器的**针对性增强**，后续统计、队列类任务优先考虑
- 容器与**异常处理**（第 8 讲）结合紧密：`d[key]` 抛 `KeyError`、`lst[i]` 抛 `IndexError`、`int(x)` 抛 `ValueError`，遍历与解析外部数据时要配套 `try-except` 或改用 `d.get()` / `discard()`
