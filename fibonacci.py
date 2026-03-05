"""
斐波那契数列计算模块
作者：小龙虾 🦞
创建时间：2026-03-05
"""

from typing import List


def fibonacci(n: int) -> int:
    """
    计算第 n 个斐波那契数（从 0 开始计数）
    
    Args:
        n: 非负整数，表示斐波那契数列的位置
        
    Returns:
        第 n 个斐波那契数
        
    Raises:
        ValueError: 当 n 为负数时
        
    Examples:
        >>> fibonacci(0)
        0
        >>> fibonacci(1)
        1
        >>> fibonacci(10)
        55
    """
    if n < 0:
        raise ValueError("n 必须是非负整数")
    if n <= 1:
        return n
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_sequence(count: int) -> List[int]:
    """
    生成前 count 个斐波那契数
    
    Args:
        count: 要生成的斐波那契数的个数
        
    Returns:
        包含前 count 个斐波那契数的列表
        
    Examples:
        >>> fibonacci_sequence(5)
        [0, 1, 1, 2, 3]
        >>> fibonacci_sequence(10)
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    if count <= 0:
        return []
    return [fibonacci(i) for i in range(count)]


if __name__ == "__main__":
    # 测试代码
    print("🦞 斐波那契数列测试")
    print("=" * 40)
    
    # 测试单个值
    print("\n前 20 个斐波那契数：")
    for i in range(20):
        print(f"  F({i:2d}) = {fibonacci(i)}")
    
    # 测试序列生成
    print("\n斐波那契序列 (前 15 个):")
    print(f"  {fibonacci_sequence(15)}")
    
    # 测试错误处理
    print("\n错误处理测试：")
    try:
        fibonacci(-1)
    except ValueError as e:
        print(f"  ✅ 正确捕获错误：{e}")
