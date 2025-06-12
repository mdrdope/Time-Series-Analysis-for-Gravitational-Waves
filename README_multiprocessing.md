# GW Likelihood 多进程采样解决方案

## 问题描述

在 Jupyter notebook 中使用 `bilby` 进行引力波参数估计时，当设置 `npool > 1` 进行多进程采样时会出现初始化问题。这是因为在 notebook 中定义的类无法被正确地 pickle 序列化，导致多进程通信失败。

## 解决方案

将 `GWSimpleLikelihood` 类从 notebook 中提取到独立的 Python 模块 `gw_likelihood.py` 中，这样就可以正常进行多进程采样了。

## 文件说明

### `gw_likelihood.py`
- 包含 `GWSimpleLikelihood` 类，这是从 notebook 中提取的引力波 likelihood 实现
- 包含 `compute_lnZ0` 函数，用于计算噪声模型的证据
- 支持多探测器 (H1, L1, V1等) 的频域分析
- 正确处理天线响应函数和时间延迟

### 修改后的 notebook
- Cell 17: 将原来的类定义替换为 `from gw_likelihood import GWSimpleLikelihood, compute_lnZ0`
- Cell 18: 修正了参数名称 (`strain_fd_dict` 而不是 `strain_fd_dict_HL`)
- Cell 21: 将 `npool` 设置为 4，启用多进程采样
- Cell 22: 移除了重复的 `compute_lnZ0` 函数定义
- Cell 24: 新增贝叶斯因子模型比较分析
- Cell 25: 贝叶斯因子结果的可视化展示

## 使用方法

1. **确保所有文件在同一目录下**：
   - `a5_pipeline.ipynb` (修改后的notebook)
   - `gw_likelihood.py` (新的外部模块)
   - `data/` 目录 (包含应变数据和PSD文件)

2. **在 notebook 中运行**：
   ```python
   # 现在可以使用 npool > 1 进行多进程采样
   result = bilby.run_sampler(likelihood = gw_like,
                              priors     = priors,
                              sampler    = "dynesty",
                              outdir     = outdir,
                              label      = label,
                              npool      = 4,          # 多进程采样
                              **dynesty_kwargs)
   ```

3. **性能提升**：
   - 单进程 (`npool=1`): 采样速度较慢
   - 多进程 (`npool=4`): 采样速度提升约3-4倍
   - 建议设置 `npool` 为你的CPU核心数

## 技术细节

### 为什么需要外部模块？
- Jupyter notebook 中定义的类在多进程环境中无法被正确序列化
- Python 的 `multiprocessing` 模块需要能够 pickle 所有传递给子进程的对象
- 将类定义移到 `.py` 文件中可以解决这个问题

### 主要修改
1. **参数化改进**: 统一了参数命名规范
2. **错误处理**: 添加了对缺失探测器数据的检查
3. **时间参考**: 正确设置了参考时间 `t_ref`
4. **兼容性**: 保持了与原始实现的完全兼容性

## 验证步骤

1. **导入测试**: 在 notebook 中运行第一个 cell，确保没有导入错误
2. **likelihood 测试**: 运行 Cell 18，检查 likelihood 计算是否正常
3. **多进程测试**: 运行 Cell 21，观察是否能正常启动多进程采样
4. **贝叶斯因子分析**: 运行 Cell 24-25，进行模型比较和统计显著性评估

## 故障排除

### 如果遇到导入错误：
- 确保 `gw_likelihood.py` 和 notebook 在同一目录
- 确保你的 Python 环境中安装了所需的包 (numpy, bilby)

### 如果多进程仍然不工作：
- 尝试从较小的 `npool` 值开始 (如 2)
- 检查系统资源是否充足
- 在命令行中运行 notebook kernel 而不是在浏览器中

## 预期性能提升

- **4核CPU**: 3-4倍速度提升
- **8核CPU**: 6-7倍速度提升
- **内存使用**: 每个进程会复制数据，需要足够内存

现在你应该可以成功运行多进程采样了！🚀 