import taichi as ti

ti.init(arch=ti.cpu)

@ti.kernel
def hello_world():
    print('Hello, world!')

hello_world()