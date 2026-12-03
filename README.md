<div align="center">

# 🔳 QR Code Generator

**A lightweight Python command-line tool for generating QR codes from URLs.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-333333?style=for-the-badge)
![QR Code](https://img.shields.io/badge/Output-PNG-2E8B57?style=for-the-badge)

</div>

## 📖 Overview

**QR Code Generator** is a simple Python project that turns a URL into a scannable QR code image. Run the script, enter a URL, choose a filename, and the generated QR code will be saved as a PNG file in the same folder as the script.

## ✨ Features

- 🔗 **URL to QR code:** Generate a QR code from a URL entered in the terminal.
- ✏️ **Custom filenames:** Choose the name of the generated image.
- 🖼️ **PNG output:** Automatically adds the `.png` extension if it is missing.
- 📂 **Predictable file location:** Saves images alongside `main.py`.
- ✅ **Save confirmation:** Prints the full path to the saved image.

## 🛠️ Tech Stack

- **Python 3** — application logic and command-line input.
- **[`qrcode`](https://pypi.org/project/qrcode/)** — QR code generation.
- **`os`** — built-in Python module for handling file paths.

## 🚀 Getting Started

### Prerequisites

Install **Python 3** and **pip** on your system.

### 1. Clone the repository

```bash
git clone https://github.com/Sankethks27/QR-Code-Generator.git
cd QR-Code-Generator
```

### 2. Install the dependency

```bash
python -m pip install qrcode[pil]
```

> On some systems, use `python3` instead of `python`.

### 3. Run the application

```bash
python qr_code_generator/main.py
```

## 💻 Example Usage

The script prompts for a URL and an output filename:

```text
Enter your url: https://github.com
Filename you want to save it as: github-qr
QR code saved at: /path/to/QR-Code-Generator/qr_code_generator/github-qr.png
```

The output path shown above is illustrative; the actual path depends on your computer.

## 🖼️ Sample Output

The repository includes an example generated QR code:

![Example QR code](qr_code_generator/Hello%20World.png)

## 📁 Project Structure

```text
QR-Code-Generator/
├── README.md
└── qr_code_generator/
    ├── main.py              # QR code generation script
    └── Hello World.png      # Sample QR code image
```

## ⚙️ How It Works

1. The program asks you to enter a URL.
2. It asks for the desired output filename.
3. If the filename does not end with `.png`, it appends that extension.
4. The `qrcode` library encodes the URL as a QR code.
5. The image is saved in the folder containing `main.py`.
6. The terminal displays the location of the saved file.

## 🤝 Contributing

Suggestions and improvements are welcome. Feel free to fork this repository, make your changes, and open a pull request.

## 👨‍💻 Author

**Sankethks27** — [GitHub Profile](https://github.com/Sankethks27)

---

<div align="center">

If you find this project useful, consider giving it a ⭐ on GitHub!

</div>

## 📧 **Contact**

**Sanketh Ks**  
- GitHub: [@Sankethks27](https://github.com/Sankethks27)
- LinkedIn: [Sanketh Ks](https://www.linkedin.com/in/sanketh-ks-181962273/)
- Email: sankethks27@gmail.com

---

⭐ **If you find this portfolio helpful or inspiring, please give it a star!** ⭐

---
