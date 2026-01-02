import h5py
import numpy as np

# Path to your dataset
dataset_path = "/nethome/wshin49/flash7/dynamic-sail/robomimic/datasets/lift/ph/low_dim_v15.hdf5"

# Open dataset
with h5py.File(dataset_path, "r") as f:
    obj_positions = []

    # Iterate through each demo
    for demo_key in f["data"]:
        # Get the first timestep (initial observation)
        obj = f[f"data/{demo_key}/obs/object"][0]  # shape (10,)
        x, y = obj[0], obj[1]  # assuming object[0:2] are x, y
        obj_positions.append([x, y])

    obj_positions = np.array(obj_positions)

    min_xy = obj_positions.min(axis=0)
    max_xy = obj_positions.max(axis=0)

print("Initial object position range:")
print(f"min x, y = {min_xy}")
print(f"max x, y = {max_xy}")
