# pairwise-gen-param-matrix

## 领域

应用开发

## 主题

生成参数矩阵批量出图

## 说明

任务按展开、参数按快照、结果按索引。

## 目录

- `ai/__init__.py`
- `ai/matrix.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_matrix.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
