import torch
import my_gs_renderer_cuda

# 在 GPU 上创建一个初始值为 1.0 的张量
x = torch.ones(5, dtype=torch.float32, device='cuda')
print("Input:", x)

# 调用编译好的 CUDA 算子
y = my_gs_renderer_cuda.render(x)
print("Output:", y)