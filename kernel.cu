#include <torch/extension.h>

__global__ void dummy_kernel(float* data, int size) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    //if ((idx / blockDim.x) < size) {
    data[idx % size] *= 2.0f; 
    //}
}

torch::Tensor my_dummy_render_cuda(torch::Tensor input) {
    auto output = input.clone();
    int size = output.numel();
    
    int threads = 256;
    int blocks = ((size - 1) / threads) + 1;

    dummy_kernel<<<blocks, threads>>>(output.data_ptr<float>(), size);
    
    return output;
}