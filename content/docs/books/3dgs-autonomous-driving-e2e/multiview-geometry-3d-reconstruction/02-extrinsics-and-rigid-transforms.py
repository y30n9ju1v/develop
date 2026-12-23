import numpy as np

# 1. z축 회전행렬 및 세계 좌표 -> 카메라 좌표 변환 함수 정의
def rotation_z(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([
        [c, -s, 0],
        [s,  c, 0],
        [0,  0, 1],
    ])

def world_to_camera(R, t, X_world):
    """세계 좌표계의 점을 카메라 좌표계로 옮긴다: X_cam = R @ X_world + t"""
    return R @ X_world + t

# 2. 카메라 외부 파라미터(R, t) 구성 (위치 C, 회전 90도)
theta = np.pi / 2
R = rotation_z(theta)
C = np.array([2.0, 0.0, 0.0])   # 카메라 중심의 세계 좌표
t = -R @ C                       # t = -R @ C

# 3. 세계 좌표계의 점 변환 및 검증
X_world = np.array([2.0, 1.0, 0.0])
X_cam = world_to_camera(R, t, X_world)
print("X_cam:", X_cam)  # [-1.  0.  0.]
assert np.allclose(X_cam, [-1.0, 0.0, 0.0], atol=1e-10)

# 4. 카메라 중심(C)은 카메라 좌표계에서 항상 원점 [0, 0, 0]으로 변환됨
C_in_cam = world_to_camera(R, t, C)
print("C_in_cam:", C_in_cam)  # [0. 0. 0.]
assert np.allclose(C_in_cam, [0.0, 0.0, 0.0], atol=1e-10)

# 5. 회전행렬의 특성 검증: 직교성(R.T @ R = I) 및 행렬식 det(R) = +1 (SO(3))
assert np.allclose(R.T @ R, np.eye(3), atol=1e-10)
assert np.isclose(np.linalg.det(R), 1.0)

# 6. 직접 해보기: 회전 없이 C=(0,0,-3)에 위치한 카메라
R_id = np.eye(3)
C2 = np.array([0.0, 0.0, -3.0])
t2 = -R_id @ C2

X_world2 = np.array([1.0, 1.0, 0.0])
X_cam2 = world_to_camera(R_id, t2, X_world2)
print("X_cam2:", X_cam2)  # [1. 1. 3.]
assert np.allclose(X_cam2, [1.0, 1.0, 3.0])
