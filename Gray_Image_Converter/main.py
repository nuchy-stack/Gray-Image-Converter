import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

original_image = None
current_image = None
image_label = None
status_label = None


def load_image(path):
    image = Image.open(path)
    return image.convert("RGB")


def apply_grayscale(image):
    return image.convert("L")


def rotate_image(image, degrees):
    return image.rotate(degrees, expand=True)


def display_image(image):
    if image is None:
        return

    target_width = 600
    target_height = 450
    image_width, image_height = image.size
    scale = min(target_width / image_width, target_height / image_height)
    new_size = (max(1, int(image_width * scale)), max(1, int(image_height * scale)))
    resampling = getattr(Image, "Resampling", Image)
    resized_image = image.resize(new_size, resampling.LANCZOS)
    photo = ImageTk.PhotoImage(resized_image)
    image_label.config(image=photo)
    image_label.image = photo


def update_status(message):
    status_label.config(text=message)


def open_image():
    global original_image, current_image

    file_path = filedialog.askopenfilename(
        title="Select an image",
        filetypes=[
            ("Image files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif;*.tif;*.tiff"),
            ("All files", "*.*"),
        ],
    )

    if not file_path:
        return

    original_image = load_image(file_path)
    current_image = original_image.copy()
    display_image(current_image)
    update_status(f"Loaded: {file_path}")


def make_gray():
    global current_image

    if current_image is None:
        update_status("Please open an image first.")
        return

    current_image = apply_grayscale(current_image)
    display_image(current_image)
    update_status("Converted to grayscale")


def rotate_left():
    global current_image

    if current_image is None:
        update_status("Please open an image first.")
        return

    current_image = rotate_image(current_image, 90)
    display_image(current_image)
    update_status("Rotated left")


def rotate_right():
    global current_image

    if current_image is None:
        update_status("Please open an image first.")
        return

    current_image = rotate_image(current_image, -90)
    display_image(current_image)
    update_status("Rotated right")


def reset_image():
    global current_image

    if original_image is None:
        update_status("Please open an image first.")
        return

    current_image = original_image.copy()
    display_image(current_image)
    update_status("Reset to original")


def save_image():
    global current_image

    if current_image is None:
        update_status("Please open an image first.")
        return

    gray_image = apply_grayscale(current_image)

    file_path = filedialog.asksaveasfilename(
        title="Save grayscale image",
        defaultextension=".png",
        filetypes=[
            ("PNG files", "*.png"),
            ("JPEG files", "*.jpg;*.jpeg"),
            ("BMP files", "*.bmp"),
        ],
    )

    if not file_path:
        return

    gray_image.save(file_path)
    update_status(f"Saved grayscale image: {file_path}")


window = tk.Tk()
window.title("Gray Image Converter")
window.geometry("700x550")
window.configure(bg="#f2f2f2")

button_frame = tk.Frame(window, bg="#f2f2f2")
button_frame.pack(pady=10)

open_button = tk.Button(button_frame, text="Open Image", command=open_image)
open_button.grid(row=0, column=0, padx=5)

gray_button = tk.Button(button_frame, text="Make Gray", command=make_gray)
gray_button.grid(row=0, column=1, padx=5)

left_button = tk.Button(button_frame, text="Rotate Left", command=rotate_left)
left_button.grid(row=0, column=2, padx=5)

right_button = tk.Button(button_frame, text="Rotate Right", command=rotate_right)
right_button.grid(row=0, column=3, padx=5)

reset_button = tk.Button(button_frame, text="Reset", command=reset_image)
reset_button.grid(row=0, column=4, padx=5)

save_button = tk.Button(button_frame, text="Save Image", command=save_image)
save_button.grid(row=0, column=5, padx=5)

status_label = tk.Label(window, text="Status: Ready", bg="#f2f2f2")
status_label.pack(pady=(0, 10))

image_label = tk.Label(window, bg="#f2f2f2")
image_label.pack(pady=10)

if __name__ == "__main__":
    window.mainloop()