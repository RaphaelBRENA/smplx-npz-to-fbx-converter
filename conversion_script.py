import bpy
import sys
import os
import numpy as np

print("--- Starting Conversion Script ---")
argv = sys.argv
argv = argv[argv.index("--") + 1:] if "--" in argv else []
if len(argv) < 2:
    print("ERROR: please use 'blender --background --python conversion_script.py -- input.npz output.fbx'")
    sys.exit(1)

input_path = os.path.abspath(argv[0])
print(f"Input file path (NPZ): {input_path}")
output_path = os.path.abspath(argv[1])
print(f"Output file path (FBX): {output_path}")

print("Clearing default scene objects...")
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
print("Scene cleared.")

def detect_gender_from_npz(npz_path):
    try:
        with np.load(npz_path, allow_pickle=True) as data:
            if "gender" in data:
                g = str(data["gender"]).strip().lower()
                if g in ("m", "male", "man"):
                    return "male"
                if g in ("f", "female", "woman"):
                    return "female"
    except Exception as e:
        print("Error reading npz file", e)
    return None

print(f"Attempting to detect gender from: {input_path}")
detected_gender = detect_gender_from_npz(input_path)
if detected_gender:
    print(f"Detected gender is: **{detected_gender.upper()}**")
else:
    print("Could not reliably detect gender.")

print(f"Importing SMPL-X animation from: {input_path}")
bpy.ops.object.smplx_add_animation(
    filepath=input_path,
    anim_format='SMPL-X',
    rest_position='GROUNDED',
    hand_reference='FLAT',
    target_framerate=30
)
print("SMPL-X animation imported successfully.")
if detected_gender is not None:
    opposite = "female" if detected_gender == "male" else "male"
    print(f"Detected gender is '{detected_gender}', removing objects named '{opposite}'...")
    for obj in list(bpy.data.objects):
        name = obj.name.lower()
        if opposite in name:
            if obj.type in {"MESH", "ARMATURE"}:
                try:
                    bpy.data.objects.remove(obj, do_unlink=True)
                    print(f"Removed object: {obj.name} (Type: {obj.type})")
                except Exception as e:
                    print(f"Could not remove {name}: {e}")

print("Exporting to FBX:", output_path)
bpy.ops.export_scene.fbx(
    filepath=output_path,
    use_selection=False,
    apply_unit_scale=True,
    bake_space_transform=True,
    add_leaf_bones=False,
    object_types={'ARMATURE', 'MESH'},
    bake_anim=True,
    bake_anim_use_all_bones=True
)
print("FBX Export **COMPLETE**.")
print("--- Script Finished Successfully ---")
