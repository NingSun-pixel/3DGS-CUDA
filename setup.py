from setuptools import setup
from torch.utils.cpp_extension import BuildExtension, CUDAExtension

setup(
    name='my_gs_renderer',
    ext_modules=[
        CUDAExtension('my_gs_renderer_cuda', [
            'ext.cpp',
            'kernel.cu',
        ])
    ],
    cmdclass={'build_ext': BuildExtension}
)