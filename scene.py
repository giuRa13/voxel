from OpenGL import GL as gl
from meshes.quad_mesh import QuadMesh


class Scene:
    def __init__(self, app):
        self.app = app
        self.quad = QuadMesh(self.app)

    def update(self):
        pass

    def render(self):
        gl.glUseProgram(self.app.shader_program.quad)
        self.quad.render()
