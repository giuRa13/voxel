from settings import *
import glm
from imgui_bundle import imgui


class Camera:
    def __init__(self, app, position=CAM_POS, yaw=-90, pitch=0):
        self.app = app
        self.position = glm.vec3(position)
        self.yaw = glm.radians(yaw)
        self.pitch = glm.radians(pitch)
        self.up = glm.vec3(0, 1, 0)
        self.right = glm.vec3(1, 0, 0)
        self.forward = glm.vec3(0, 0, -1)

        self.fov = FOV_DEG
        self.m_proj = glm.perspective(V_FOV, ASPECT_RATIO, NEAR, FAR)
        self.m_model = glm.mat4(1.0)
        self.m_view = glm.mat4(1.0)

    def update(self, width, height):
        self.keyboard_control()
        self.mouse_control()
        self.mouse_scroll()
        self.update_vectors()
        self.update_projection_matrix(width, height)
        self.update_view_matrix()

    def update_projection_matrix(self, width, height):
        aspect_ratio = width / height if height > 0 else 1
        # V_FOV is glm.radians(60) from settings
        # self.m_proj = glm.perspective((V_FOV), aspect_ratio, NEAR, FAR)
        self.m_proj = glm.perspective(
            glm.radians(self.fov), aspect_ratio, NEAR, FAR)

    def update_view_matrix(self):
        self.m_view = glm.lookAt(
            self.position, self.position + self.forward, self.up)

    def update_vectors(self):
        self.forward.x = glm.cos(self.yaw) * glm.cos(self.pitch)
        self.forward.y = glm.sin(self.pitch)
        self.forward.z = glm.sin(self.yaw) * glm.cos(self.pitch)

        self.forward = glm.normalize(self.forward)
        self.right = glm.normalize(glm.cross(self.forward, glm.vec3(0, 1, 0)))
        self.up = glm.normalize(glm.cross(self.right, self.forward))

    # ------------------------------------------------------------------

    def rotate_pitch(self, delta_y):
        self.pitch -= delta_y
        self.pitch = glm.clamp(self.pitch, -PITCH_MAX, PITCH_MAX)

    def rotate_yaw(self, delta_x):
        self.yaw += delta_x

    def move_left(self, velocity):
        self.position -= self.right * velocity

    def move_right(self, velocity):
        self.position += self.right * velocity

    def move_up(self, velocity):
        self.position += self.up * velocity

    def move_down(self, velocity):
        self.position -= self.up * velocity

    def move_forward(self, velocity):
        self.position += self.forward * velocity

    def move_back(self, velocity):
        self.position -= self.forward * velocity

    # ------------------------------------------------------------------

    def keyboard_control(self):
        if imgui.is_window_focused():
            vel = CAM_SPEED * self.app.delta_time

            if imgui.is_key_down(imgui.Key.w):
                self.move_up(vel)
            if imgui.is_key_down(imgui.Key.s):
                self.move_down(vel)
            if imgui.is_key_down(imgui.Key.d):
                self.move_right(vel)
            if imgui.is_key_down(imgui.Key.a):
                self.move_left(vel)
            if imgui.is_key_down(imgui.Key.q):
                self.move_forward(vel)
            if imgui.is_key_down(imgui.Key.e):
                self.move_back(vel)

    def mouse_control(self):
        if imgui.is_window_hovered():
            if imgui.is_mouse_dragging(imgui.MouseButton_.right) | imgui.is_key_down(imgui.Key.m):
                io = imgui.get_io()
                mouse_dx = io.mouse_delta.x
                mouse_dy = io.mouse_delta.y

                if mouse_dx:
                    self.rotate_yaw(delta_x=mouse_dx * MOUSE_SENSITIVITY)
                if mouse_dy:
                    self.rotate_pitch(delta_y=mouse_dy * MOUSE_SENSITIVITY)

    def mouse_scroll(self):
        if imgui.is_window_hovered():
            mouse_wheel = imgui.get_io().mouse_wheel
            if mouse_wheel != 0:
                self.fov -= mouse_wheel * ZOOM_SENSITIVITY
                self.fov = glm.clamp(self.fov, MIN_FOV, MAX_FOV)
