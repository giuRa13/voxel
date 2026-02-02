from OpenGL import GL as gl
import glm
from OpenGL.GL.shaders import compileProgram, compileShader


class ShaderProgram:
    def __init__(self, app):
        self.app = app
        self.camera = app.camera
        self.quad = self.get_program(shader_name="quad")

        self.loc_m_proj = gl.glGetUniformLocation(self.quad, 'm_proj')
        self.loc_m_view = gl.glGetUniformLocation(self.quad, 'm_view')
        self.loc_m_model = gl.glGetUniformLocation(self.quad, 'm_model')

        self.set_uniforms_on_init()

    def get_program(self, shader_name):
        with open(f'shaders/{shader_name}.vert') as file:
            vertex_shader_source = file.read()
        with open(f'shaders/{shader_name}.frag') as file:
            fragment_shader_source = file.read()

        program = compileProgram(
            compileShader(vertex_shader_source, gl.GL_VERTEX_SHADER),
            compileShader(fragment_shader_source, gl.GL_FRAGMENT_SHADER)
        )
        return program

    def set_uniforms_on_init(self):
        gl.glUseProgram(self.quad)

        if self.loc_m_model != -1:
            identity = glm.mat4(1.0)
            gl.glUniformMatrix4fv(self.loc_m_model, 1,
                                  gl.GL_FALSE, glm.value_ptr(identity))

    def update(self):
        gl.glUseProgram(self.quad)

        if self.loc_m_proj != -1:
            gl.glUniformMatrix4fv(
                self.loc_m_proj, 1, gl.GL_FALSE, glm.value_ptr(self.camera.m_proj))

        # Upload View Matrix (for movement)
        if self.loc_m_view != -1:
            gl.glUniformMatrix4fv(
                self.loc_m_view, 1, gl.GL_FALSE, glm.value_ptr(self.camera.m_view))


# Uniform variable are global variables in shader that stay the same for every vertex in a single draw call.
