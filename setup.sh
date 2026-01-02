salloc -Gl40s -Arl2-lab -c13
source ~/flash7/miniconda3/bin/activate
conda activate dynamic-sail
export MUJOCO_GL=egl
export EGL_DEVICE_ID=0
export MUJOCO_EGL_DEVICE_ID=0