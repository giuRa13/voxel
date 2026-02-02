import numpy as np
import ctypes
from OpenGL import GL as gl


class BaseMesh:
    def __init__(self, app):
        self.app = app
        self.vao = None
        self.vbo = None
        self.n_vertices = 0

    def get_vertex_data(self) -> np.ndarray:
        return np.array([], dtype='float32')

    def get_vao(self):
        vertex_data = self.get_vertex_data()
        # Each vertex has 6 floats (3 position + 3 color)
        # We need the count of vertices (6), not total floats (36)
        self.n_vertices = len(vertex_data) // 6

        self.vao = gl.glGenVertexArrays(1)  # the Container
        gl.glBindVertexArray(self.vao)

        self.vbo = gl.glGenBuffers(1)  # the Storage
        gl.glBindBuffer(gl.GL_ARRAY_BUFFER, self.vbo)
        gl.glBufferData(gl.GL_ARRAY_BUFFER, vertex_data.nbytes,
                        vertex_data, gl.GL_STATIC_DRAW)
        # GL_STATIC_DRAW: Tells the GPU: "I am going to upload this once and draw it many times optimize, for speed."

        # Stride: 6 floats * 4 bytes = 24 bytes
        # from the start of the first vertex to the start of the next vertex, jump 24 bytes.
        stride = 24
        program = self.app.shader_program.quad

        # in_position (Offset 0)
        loc_pos = gl.glGetAttribLocation(program, 'in_position')
        if loc_pos != -1:
            gl.glEnableVertexAttribArray(loc_pos)
            gl.glVertexAttribPointer(
                loc_pos, 3, gl.GL_FLOAT, gl.GL_FALSE, stride, ctypes.c_void_p(0))

        # in_color (Offset 12 bytes / 3 floats)
        loc_col = gl.glGetAttribLocation(program, 'in_color')
        if loc_col != -1:
            gl.glEnableVertexAttribArray(loc_col)
            gl.glVertexAttribPointer(
                loc_col, 3, gl.GL_FLOAT, gl.GL_FALSE, stride, ctypes.c_void_p(12))

        gl.glBindVertexArray(0)
        return self.vao

    def render(self):
        # print(f"Drawing {self.n_vertices} vertices")
        gl.glBindVertexArray(self.vao)
        gl.glDrawArrays(gl.GL_TRIANGLES, 0, self.n_vertices)
        gl.glBindVertexArray(0)
