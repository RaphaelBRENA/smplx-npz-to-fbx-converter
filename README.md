# smplx-npz-to-fbx-converter

A command-line tool using Blender's Python API to convert SMPL-X human animation data from an NPZ archive directly into an FBX file. This script automates the process of loading an SMPL-X animation into Blender and exporting the resulting animated 3D model to a standard FBX file format, suitable for use in game engines or other 3D applications.

## 🧩 Features

- ✅ Converts `.npz` SMPL-X animations into `.fbx`
- ✅ Automatically detects gender from the NPZ file
- ✅ Removes unnecessary meshes/armatures
- ✅ Fully automated, runs in **headless (background)** Blender mode

## ⚙️ Requirements

- **Blender** 3.0 or later
- **SMPL-X Blender Add-on** (required to import `.npz` animation files)
- **Python 3.10+** (bundled with Blender)
- **NumPy** (Blender’s Python environment)

## 🧠 Installation Setup

### 1. Install Blender

Download and install the latest version of Blender from  
👉 [https://www.blender.org/download/](https://www.blender.org/download/)

### 2. Install the SMPL-X Add-on

You need the **SMPL-X Blender add-on**.

1. Download it from the official [website](https://smpl-x.is.tue.mpg.de/download.php).
2. In Blender, go to **Edit → Preferences → Add-ons → Install...**
3. Select the downloaded `.zip` and enable the add-on.

### 3. Install NumPy in Blender’s Python Environment

Open a terminal and run (replace the Blender path if needed):

```bash
# Go to Blender's Python directory
cd "C:\Program Files\Blender Foundation\Blender 4.2\4.2\python\bin"

# Install pip if missing
./python.exe -m ensurepip

# Install numpy
./python.exe -m pip install numpy
```

## 🚀 Usage

Run the conversion script from the command line in background mode:

```bash
blender --background --python conversion_script.py -- input_animation.npz output_animation.fbx
```

Example:

```bash
blender --background --python conversion_script.py -- ./data/mocap_sample.npz ./exports/mocap_sample.fbx
```

## 📁 Project Structure

```bash
smplx_to_fbx_converter/
│
├── conversion_script.py
├── README.md
├── LICENSE
└── examples/
    ├── sample_input.npz
    └── sample_output.fbx
```

## ⚠️ Notes

- The .npz file must contain a valid SMPL-X animation (with body poses, joints, etc.).

- If gender cannot be detected, both male and female meshes may remain in the scene.

- The export uses Blender’s FBX exporter with baked animation and no leaf bones.

## 🧑‍💻 Author

Raphaël BRENA. Please contact me via [Email](mailto:raphael.brena.2005@gmail.com) or [LinkedIn](https://www.linkedin.com/in/rapha%C3%ABl-brena-30641b355/).

## 📜 License

This project is released under the MIT License.
