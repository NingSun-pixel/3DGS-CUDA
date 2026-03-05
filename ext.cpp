#include <torch/extension.h>

// 声明定义在 CUDA 文件中的函数
torch::Tensor my_dummy_render_cuda(torch::Tensor input);

// 绑定到 Python
PYBIND11_MODULE(TORCH_EXTENSION_NAME, m) {
    m.def("render", &my_dummy_render_cuda, "Dummy Render (CUDA)");
}