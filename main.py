# import ctypes
from settings import *
from OpenGL import GL as gl
import glfw
from imgui_bundle import imgui, immapp, hello_imgui, ImVec2, ImVec4
from framebuffer import Framebuffer
from shaders import ShaderProgram
from camera import Camera
from scene import Scene


class VoxelEngine:
    def __init__(self):
        self.shader_program = None
        self.time_last_frame = 0.0
        self.delta_time = 0.0
        self.fps = 0.0
        self.vsync_enabled = True
        self.main_fbo = Framebuffer()

    def on_init(self):
        gl.glEnable(gl.GL_DEPTH_TEST)
        gl.glEnable(gl.GL_CULL_FACE)
        gl.glEnable(gl.GL_BLEND)
        gl.glBlendFunc(gl.GL_SRC_ALPHA, gl.GL_ONE_MINUS_SRC_ALPHA)

        self.camera = Camera(self)
        self.shader_program = ShaderProgram(self)
        self.scene = Scene(self)
        self.time_last_frame = imgui.get_time()

    def render_to_texture(self, w, h):
        self.main_fbo.update(w, h)
        self.camera.update(w, h)

        self.main_fbo.bind()

        if self.shader_program:
            self.shader_program.update()

        self.render()

        self.main_fbo.unbind()
        return self.main_fbo.texture_id

    def render(self):
        gl.glClearColor(0.1, 0.2, 0.5, 1.0)
        gl.glClear(gl.GL_COLOR_BUFFER_BIT | gl.GL_DEPTH_BUFFER_BIT)

        self.scene.render()

    def handle_events(self):
        io = imgui.get_io()
        if not io.want_capture_keyboard:
            if io.key_ctrl and imgui.is_key_pressed(imgui.Key.c):
                hello_imgui.get_runner_params().app_shall_exit = True

    def update(self):
        self.handle_events()
        self.scene.update()

        current_time = imgui.get_time()
        self.delta_time = current_time - self.time_last_frame
        if self.delta_time > 0:
            self.fps = 1.0 / self.delta_time
        self.time_last_frame = current_time

# ------------------------------------------------------------------

    def gui_controls(self):
        imgui.text(f"FPS: {self.fps:.1f}")
        imgui.text(f"Delta Time: {self.delta_time:.4f} s")
        imgui.separator()
        imgui.text(f"ImGui Avg FPS: {imgui.get_io().framerate:.1f}")
        imgui.separator()

        imgui.text("V-Sync:")
        if imgui.radio_button("On", self.vsync_enabled):
            self.vsync_enabled = True
            glfw.swap_interval(1)  # Cap at monitor refresh (e.g. 60)
        imgui.same_line()
        if imgui.radio_button("Off", not self.vsync_enabled):
            self.vsync_enabled = False
            glfw.swap_interval(0)  # Uncap FPS

    def gui_main_view(self):
        region = imgui.get_content_region_avail()
        w, h = int(region.x), int(region.y)

        if w > 1 and h > 1:
            raw_id = self.render_to_texture(w, h)
            tex_ref = imgui.ImTextureRef(raw_id)
            # (Flipped UVs for OpenGL)
            imgui.image(tex_ref, ImVec2(w, h), ImVec2(0, 1), ImVec2(1, 0))


def main():
    engine = VoxelEngine()
    params = hello_imgui.RunnerParams()
    params.callbacks.post_init = engine.on_init
    params.callbacks.pre_new_frame = engine.update

    params.app_window_params.window_title = "Voxel Engine"
    params.app_window_params.window_geometry.size = (
        int(WIN_RES.x), int(WIN_RES.y)
    )
    params.imgui_window_params.background_color = imgui.ImVec4(
        0.12, 0.12, 0.12, 1.0)
    params.app_window_params.restore_previous_geometry = False
    params.fps_idling.enable_idling = False
    # params.callbacks.post_init = disable_vsync

    # Docking
    params.imgui_window_params.default_imgui_window_type = hello_imgui.DefaultImGuiWindowType.provide_full_screen_dock_space
    params.imgui_window_params.enable_viewports = True
    params.docking_params.layout_condition = hello_imgui.DockingLayoutCondition.application_start

    params.docking_params.docking_splits = [
        hello_imgui.DockingSplit(
            initial_dock_="MainDockSpace",
            new_dock_="LeftPanel",
            direction_=imgui.Dir.left,
            ratio_=0.25,
        )
    ]
    # IMPORTANT: gui_function_ must contain ONLY content, NO imgui.begin()
    params.docking_params.dockable_windows = [
        hello_imgui.DockableWindow(
            label_="Controls",
            dock_space_name_="LeftPanel",
            gui_function_=engine.gui_controls
        ),
        hello_imgui.DockableWindow(
            label_="Main View",
            dock_space_name_="MainDockSpace",
            gui_function_=engine.gui_main_view
        ),
    ]

    immapp.run(params)


if __name__ == "__main__":
    main()
