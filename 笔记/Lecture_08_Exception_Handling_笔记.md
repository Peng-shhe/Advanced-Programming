# Lecture 08 · Exception Handling 异常处理

> 课程：Advanced programming（Zibang Zhang, JNU）
> 课件：Lecture_08_Exception_Handling.pptx（共 9 页）

---

## 一、Exception 异常是什么

- 当程序发生错误（即**异常 exception**）时，Python 默认会**停止运行**并生成一条错误信息（traceback）
- 异常处理的目的是：**优雅地管理运行时错误，防止程序崩溃**

## 二、为什么要做异常处理

- 将**错误处理代码**与**正常业务代码分离**
- 使程序更**健壮（robust）**、更**易维护（maintainable）**

---

## 三、基本语法：try-except

| 块 | 作用 |
| --- | --- |
| `try` | 包含**可能抛出异常**的代码 |
| `except` | **捕获并处理**指定异常；可以有多个 except 块 |

```python
divisor = float(input(r'Divisor:'))
try:
    # 可能抛出异常的代码
    result = 10 / divisor
    print('Result = %0.2f' % (result))
except ZeroDivisionError:
    # 异常处理代码
    print("Cannot divide by zero!")
```

要点：`except` 后面跟**具体的异常类型**；只有 try 块中发生对应异常时才会进入该 except 块。

## 四、完整结构：try-except-else-finally

四个块的职责：

| 块 | 何时执行 |
| --- | --- |
| `try` | 先执行，测试一段代码是否出错 |
| `except` | 出错时执行，处理错误（可多个，按顺序匹配） |
| `else` | **没有出错时**执行 |
| `finally` | **无论是否出错都执行**（常用于清理） |

综合示例（读文件并解析数字）：

```python
try:
    # 风险代码
    file = open("data.txt", "r")
    content = file.read()
    number = int(content)
except FileNotFoundError:
    # 处理具体异常
    print("File not found")
except ValueError:
    # 处理另一种具体异常
    print("File doesn't contain a valid number")
except Exception as e:
    # 兜底：捕获其余所有异常
    print(f"Unexpected error: {e}")
else:
    # 无异常时执行
    print(f"Successfully read: {number}")
finally:
    # 总是执行：清理资源
    print("Cleanup complete")
    if 'file' in locals():
        file.close()
```

要点：
- 多个 except **从上到下依次匹配**，具体的异常类型应放在前面，兜底的 `except Exception` 放最后
- `except Exception as e` 可以拿到异常对象 `e`，打印出具体错误信息
- `finally` 的典型用途：关闭文件、释放资源（对比上一讲 `try/finally` 保证 `file.close()` 的写法）

---

## 五、常见内置异常（Common Built-in Exceptions）

> 课件第 7 页为图片表格，以下为 Python 常用内置异常对照：

| 异常 | 触发场景 |
| --- | --- |
| `SyntaxError` | 语法错误（解释器解析阶段） |
| `IndentationError` | 缩进错误 |
| `NameError` | 使用了未定义的变量 |
| `TypeError` | 类型不匹配（如 `'1' + 2`） |
| `ValueError` | 类型正确但值不合法（如 `int('abc')`） |
| `IndexError` | 序列下标越界 |
| `KeyError` | 字典中不存在的键 |
| `AttributeError` | 对象没有该属性/方法 |
| `ZeroDivisionError` | 除以零 |
| `FileNotFoundError` | 打开不存在的文件 |
| `ImportError` | 导入模块失败 |
| `StopIteration` | 迭代器没有下一个元素 |
| `KeyboardInterrupt` | 用户按 Ctrl+C 中断 |

记忆要点：**异常都是类**，基类为 `BaseException`，常规业务异常继承自 `Exception`。

---

## 六、主动抛出异常：raise

用 `raise` 显式抛出异常，常用于**参数校验**：

```python
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age seems unrealistic")
    return age

try:
    validate_age(-5)
except ValueError as e:
    print(f"Validation error: {e}")
```

要点：`raise 异常类型("提示信息")`；抛出后由上层 try-except 捕获处理。

## 七、自定义异常

通过**继承 Exception** 创建自己的异常类：

```python
class InsufficientFundsError(Exception):
    """Raised when account balance is insufficient"""
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Cannot withdraw ${amount}. Balance: ${balance}")

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount
        return self.balance

try:
    account = BankAccount(100)
    account.withdraw(150)
except InsufficientFundsError as e:
    print(e)  # Cannot withdraw $150. Balance: $100
```

要点：
- 自定义异常类名一般以 `Error` 结尾
- `super().__init__(msg)` 把错误信息传给父类，`print(e)` 时显示
- 可以在异常对象上挂载额外数据（`balance`、`amount`），便于调用方处理

---

## 八、本讲知识脉络

```
异常概念 ──► try-except 基础 ──► try-except-else-finally 完整结构
     │
     ├── 常见内置异常（异常即类）
     ├── raise 主动抛出（参数校验）
     └── 自定义异常（继承 Exception + super().__init__）
```

与上一讲（Files）的衔接：文件操作是异常的高发场景（`FileNotFoundError`、`ValueError`），`try/finally` 保证文件关闭、本讲 `finally` 清理资源是同一思想的延伸。
