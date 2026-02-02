import numpy as np
from meshes.base_mesh import BaseMesh


class QuadMesh(BaseMesh):
    def __init__(self, app):
        super().__init__(app)
        self.vao = self.get_vao()

    def get_vertex_data(self):
        data = [
            (0.5,  0.5, 0.0,  0, 1, 0),  # Top Right
            (-0.5,  0.5, 0.0,  1, 0, 0),  # Top Left
            (-0.5, -0.5, 0.0,  1, 1, 0),  # Bottom Left

            (0.5,  0.5, 0.0,  0, 1, 0),  # Top Right
            (-0.5, -0.5, 0.0,  1, 1, 0),  # Bottom Left
            (0.5, -0.5, 0.0,  0, 0, 1)  # Bottom Right
        ]
        return np.array(data, dtype='float32').flatten()
