import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageFilter
import os
from pathlib import Path

class QuickBlurApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quick Blur Tool - Sensitive Info Redactor")
        self.root.geometry("1200x900")
        self.root.configure(bg="#2b2b2b")

        # Application State
        self.original_image = None  # The Pillow Image object
        self.display_image = None   # The reference for Tkinter to stop GC
        self.filepath = None
        self.rect_start_x = None
        self.rect_start_y = None
        self.current_rect = None
        self.backup_image = None
        
        # --- UI Layout ---
        
        # 1. Control Panel (Top)
        control_frame = tk.Frame(root, padx=15, pady=15, bg="#1e1e1e")
        control_frame.pack(side=tk.TOP, fill=tk.X)

        btn_open = tk.Button(
            control_frame, 
            text="📁 Open Image", 
            command=self.load_image, 
            bg="#0078d4", 
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=15,
            relief=tk.FLAT,
            cursor="hand2"
        )
        btn_open.pack(side=tk.LEFT, padx=5)

        btn_save = tk.Button(
            control_frame, 
            text="💾 Save Image", 
            command=self.save_image, 
            bg="#107c10",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=15,
            relief=tk.FLAT,
            cursor="hand2"
        )
        btn_save.pack(side=tk.LEFT, padx=5)
        
        btn_reset = tk.Button(
            control_frame, 
            text="🔄 Reset All", 
            command=self.reset_image, 
            bg="#d13438",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=15,
            relief=tk.FLAT,
            cursor="hand2"
        )
        btn_reset.pack(side=tk.LEFT, padx=5)

        lbl_instruct = tk.Label(
            control_frame, 
            text="💡 Click and drag on the image to blur sensitive areas", 
            bg="#1e1e1e", 
            fg="#ffffff",
            font=("Segoe UI", 10)
        )
        lbl_instruct.pack(side=tk.RIGHT, padx=10)

        # 2. Canvas Area (Scrollable)
        self.canvas_frame = tk.Frame(root, bg="#2b2b2b")
        self.canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.v_scroll = tk.Scrollbar(self.canvas_frame, orient=tk.VERTICAL)
        self.h_scroll = tk.Scrollbar(self.canvas_frame, orient=tk.HORIZONTAL)

        self.canvas = tk.Canvas(
            self.canvas_frame, 
            bg="#3c3c3c", 
            yscrollcommand=self.v_scroll.set, 
            xscrollcommand=self.h_scroll.set,
            highlightthickness=0
        )
        
        self.v_scroll.config(command=self.canvas.yview)
        self.h_scroll.config(command=self.canvas.xview)

        self.v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Status bar
        self.status_bar = tk.Label(
            root, 
            text="Ready - Open an image to start", 
            bg="#1e1e1e", 
            fg="#ffffff",
            font=("Segoe UI", 9),
            anchor=tk.W,
            padx=10,
            pady=5
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        # --- Event Bindings ---
        self.canvas.bind("<ButtonPress-1>", self.on_button_press)
        self.canvas.bind("<B1-Motion>", self.on_move_press)
        self.canvas.bind("<ButtonRelease-1>", self.on_button_release)

    def load_image(self):
        file_path = filedialog.askopenfilename(
            title="Select an image to blur",
            filetypes=[
                ("All Image Files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif;*.tiff"),
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg;*.jpeg"),
                ("All files", "*.*")
            ]
        )
        if not file_path:
            return
        
        try:
            self.filepath = file_path
            self.original_image = Image.open(file_path)
            self.backup_image = self.original_image.copy()  # Keep a clean copy for reset
            self.refresh_canvas()
            
            filename = os.path.basename(file_path)
            self.status_bar.config(text=f"Loaded: {filename} ({self.original_image.width}x{self.original_image.height})")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image:\n{str(e)}")

    def reset_image(self):
        if self.backup_image:
            self.original_image = self.backup_image.copy()
            self.refresh_canvas()
            self.status_bar.config(text="Image reset to original")

    def refresh_canvas(self):
        # Update the canvas with the current state of self.original_image
        self.display_image = ImageTk.PhotoImage(self.original_image)
        
        # Reset canvas
        self.canvas.delete("all")
        self.canvas.config(scrollregion=(0, 0, self.original_image.width, self.original_image.height))
        self.canvas.create_image(0, 0, image=self.display_image, anchor=tk.NW)

    def on_button_press(self, event):
        # Save starting coordinates taking scroll into account
        self.rect_start_x = self.canvas.canvasx(event.x)
        self.rect_start_y = self.canvas.canvasy(event.y)
        
        # Create a visual rectangle selection tool
        if self.current_rect:
            self.canvas.delete(self.current_rect)
        self.current_rect = self.canvas.create_rectangle(
            self.rect_start_x, self.rect_start_y, 
            self.rect_start_x, self.rect_start_y, 
            outline="#ff4444", 
            width=3,
            dash=(5, 5)
        )

    def on_move_press(self, event):
        cur_x = self.canvas.canvasx(event.x)
        cur_y = self.canvas.canvasy(event.y)
        
        # Expand the rectangle as mouse drags
        self.canvas.coords(self.current_rect, self.rect_start_x, self.rect_start_y, cur_x, cur_y)
        
        # Update status with selection size
        width = abs(cur_x - self.rect_start_x)
        height = abs(cur_y - self.rect_start_y)
        self.status_bar.config(text=f"Selecting area: {int(width)}x{int(height)} pixels")

    def on_button_release(self, event):
        cur_x = self.canvas.canvasx(event.x)
        cur_y = self.canvas.canvasy(event.y)

        # Remove the red selection box
        self.canvas.delete(self.current_rect)

        # Calculate coordinates for cropping
        left = min(self.rect_start_x, cur_x)
        top = min(self.rect_start_y, cur_y)
        right = max(self.rect_start_x, cur_x)
        bottom = max(self.rect_start_y, cur_y)

        # Ignore tiny clicks
        if (right - left) < 5 or (bottom - top) < 5:
            self.status_bar.config(text="Selection too small - try again")
            return

        # --- The Blur Logic ---
        try:
            # 1. Crop the selected area from the actual Pillow image
            box = (int(left), int(top), int(right), int(bottom))
            region = self.original_image.crop(box)
            
            # 2. Apply Heavy Gaussian Blur (Radius 20 for strong redaction)
            blurred_region = region.filter(ImageFilter.GaussianBlur(radius=20))
            
            # 3. Paste the blurred region back onto the Pillow image
            self.original_image.paste(blurred_region, box)
            
            # 4. Refresh UI
            self.refresh_canvas()
            
            self.status_bar.config(text=f"Blurred area: {int(right-left)}x{int(bottom-top)} pixels")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to blur area:\n{str(e)}")

    def save_image(self):
        if not self.original_image or not self.filepath:
            messagebox.showwarning("No Image", "Please load an image first!")
            return
        
        try:
            # Get the original file's directory and name
            original_dir = os.path.dirname(self.filepath)
            original_filename = os.path.basename(self.filepath)
            original_name, original_ext = os.path.splitext(original_filename)
            
            # Create "blur previews" folder in the same directory
            output_folder = os.path.join(original_dir, "blur previews")
            os.makedirs(output_folder, exist_ok=True)
            
            # Generate output filename
            output_filename = f"{original_name}_blurred{original_ext}"
            output_path = os.path.join(output_folder, output_filename)
            
            # Handle duplicate filenames by adding a counter
            counter = 1
            while os.path.exists(output_path):
                output_filename = f"{original_name}_blurred_{counter}{original_ext}"
                output_path = os.path.join(output_folder, output_filename)
                counter += 1
            
            # Save with maximum quality (for JPEG) or lossless (for PNG)
            if original_ext.lower() in ['.jpg', '.jpeg']:
                self.original_image.save(output_path, quality=100, subsampling=0)
            else:
                self.original_image.save(output_path)
            
            self.status_bar.config(text=f"Saved: {output_filename}")
            messagebox.showinfo(
                "Success", 
                f"Image saved successfully!\n\nLocation:\n{output_path}"
            )
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save image:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = QuickBlurApp(root)
    root.mainloop()
