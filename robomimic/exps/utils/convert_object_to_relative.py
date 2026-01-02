import h5py
import numpy as np
import argparse

def convert_object_to_relative(dataset_path, output_path=None):
    output_path = output_path or dataset_path

    with h5py.File(dataset_path, 'r') as f_in, h5py.File(output_path, 'w') as f_out:
        if "mask" in f_in:
            f_in.copy("mask", f_out)

        f_out.create_group("data")

        for ep in f_in["data"]:
            grp_in = f_in[f"data/{ep}"]
            grp_out = f_out.create_group(f"data/{ep}")
            for attr, val in grp_in.attrs.items():
                grp_out.attrs[attr] = val

            for key in grp_in.keys():
                if key in ("obs", "next_obs"):
                    grp_out.create_group(key)
                    eef_pos = grp_in[f"{key}/robot0_eef_pos"][()]
                    # compute EEF velocity via finite differences
                    eef_vel = np.zeros_like(eef_pos)
                    eef_vel[1:] = eef_pos[1:] - eef_pos[:-1]

                    for obs_k in grp_in[key]:
                        data = grp_in[f"{key}/{obs_k}"][()]
                        if obs_k == "object":
                            # relative position
                            data[:, :3] -= eef_pos
                            # relative velocity if available
                            if data.shape[1] >= 10:
                                data[:, 7:10] -= eef_vel
                        grp_out[f"{key}/{obs_k}"] = data
                else:
                    grp_out[key] = grp_in[key][()]

        if "data" in f_in:
            for attr, val in f_in["data"].attrs.items():
                f_out["data"].attrs[attr] = val

    print(f"✅ Saved dataset with relative object position (and velocity if present) to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", required=True, help="path to input HDF5 dataset")
    parser.add_argument("--output", default=None, help="path to save modified dataset (default: overwrite input)")
    args = parser.parse_args()
    convert_object_to_relative(args.dataset, args.output)
