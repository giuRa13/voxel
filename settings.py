from numba import njit
import numpy as np
import glm
import math


WIN_RES = glm.vec2(960, 540)
BG_COLOR = glm.vec3(0.1, 0.16, 0.25)

ASPECT_RATIO = WIN_RES.x / WIN_RES.y
FOV_DEG = 60
V_FOV = glm.radians(FOV_DEG)
H_FOV = 2 * math.atan(math.tan(V_FOV * 0.5) * ASPECT_RATIO)
NEAR = 0.1
FAR = 2000.0
PITCH_MAX = glm.radians(89)

CAM_SPEED = 0.5
CAM_ROT_SPEED = 0.03
CAM_POS = glm.vec3(0, 0, 5)
MOUSE_SENSITIVITY = 0.002

ZOOM_SENSITIVITY = 2.0
MIN_FOV = 10.0  # Maximum zoom in
MAX_FOV = 90.0
