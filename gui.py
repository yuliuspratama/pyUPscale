"""
GUI Module
Main graphical user interface for the image upscaling application
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import threading
import os
from image_processor import ImageProcessor


class ImageUpscaleGUI:
    """Main GUI application for image upscaling"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Image Upscale 8K")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Variables
        self.input_image_path = None
        self.original_image = None
        self.upscaled_image = None
        self.preview_size = (400, 300)
        
        # Check all methods availability
        self.methods_status = ImageProcessor.check_all_methods()
        
        # Check individual availability
        self.ai_available, self.ai_library, self.ai_message = ImageProcessor.check_ai_support()
        self.opencv_available, self.opencv_message = ImageProcessor.check_opencv_available()
        self.esrgan_available, self.esrgan_message = ImageProcessor.check_esrgan_available()
        self.waifu2x_available, self.waifu2x_message = ImageProcessor.check_waifu2x_available()
        
        # Setup UI
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the user interface"""
        
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Image Upscale ke 8K", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Left panel - Controls
        control_frame = ttk.LabelFrame(main_frame, text="Kontrol", padding="10")
        control_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # File selection
        ttk.Button(control_frame, text="Pilih Gambar", command=self.load_image).grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        self.file_label = ttk.Label(control_frame, text="Tidak ada file dipilih", wraplength=200)
        self.file_label.grid(row=1, column=0, columnspan=2, pady=5)
        
        # Image info
        self.info_label = ttk.Label(control_frame, text="", font=("Arial", 9))
        self.info_label.grid(row=2, column=0, columnspan=2, pady=5)
        
        # Separator
        ttk.Separator(control_frame, orient=tk.HORIZONTAL).grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        # Resolution settings
        ttk.Label(control_frame, text="Resolusi Target:", font=("Arial", 10, "bold")).grid(row=4, column=0, columnspan=2, sticky=tk.W, pady=(5, 10))
        
        # Width
        ttk.Label(control_frame, text="Lebar (px):").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.width_var = tk.StringVar(value="3840")
        width_entry = ttk.Entry(control_frame, textvariable=self.width_var, width=15)
        width_entry.grid(row=5, column=1, pady=5, padx=(5, 0))
        
        # Height
        ttk.Label(control_frame, text="Tinggi (px):").grid(row=6, column=0, sticky=tk.W, pady=5)
        self.height_var = tk.StringVar(value="2160")
        height_entry = ttk.Entry(control_frame, textvariable=self.height_var, width=15)
        height_entry.grid(row=6, column=1, pady=5, padx=(5, 0))
        
        # Max resolution label
        max_res_label = ttk.Label(control_frame, text=f"Max: {ImageProcessor.MAX_WIDTH}x{ImageProcessor.MAX_HEIGHT}", 
                                 font=("Arial", 8), foreground="gray")
        max_res_label.grid(row=7, column=0, columnspan=2, pady=5)
        
        # Preserve aspect ratio
        self.aspect_ratio_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(control_frame, text="Pertahankan Aspect Ratio", 
                        variable=self.aspect_ratio_var).grid(row=8, column=0, columnspan=2, sticky=tk.W, pady=10)
        
        # Separator
        ttk.Separator(control_frame, orient=tk.HORIZONTAL).grid(row=9, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        # Upscaling method
        ttk.Label(control_frame, text="Metode Upscaling:", font=("Arial", 10, "bold")).grid(row=10, column=0, columnspan=2, sticky=tk.W, pady=(5, 10))
        
        self.method_var = tk.StringVar(value="lanczos")
        row_offset = 11
        
        # Traditional methods (always available)
        ttk.Label(control_frame, text="Tradisional:", font=("Arial", 9, "bold")).grid(row=row_offset, column=0, columnspan=2, sticky=tk.W, pady=(0, 2))
        row_offset += 1
        
        traditional_methods = [
            ("Lanczos (Terbaik)", "lanczos"),
            ("Bicubic", "bicubic"),
            ("Bilinear", "bilinear"),
            ("Hamming", "hamming"),
            ("Nearest", "nearest"),
            ("Box", "box")
        ]
        
        for i, (text, value) in enumerate(traditional_methods):
            ttk.Radiobutton(control_frame, text=text, variable=self.method_var, 
                           value=value).grid(row=row_offset+i, column=0, columnspan=2, sticky=tk.W, pady=1)
        
        row_offset += len(traditional_methods)
        
        # Separator before OpenCV methods
        ttk.Separator(control_frame, orient=tk.HORIZONTAL).grid(row=row_offset, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        row_offset += 1
        
        # OpenCV methods section
        ttk.Label(control_frame, text="OpenCV Methods:", font=("Arial", 9, "bold"), foreground="blue").grid(row=row_offset, column=0, columnspan=2, sticky=tk.W, pady=(5, 2))
        row_offset += 1
        
        # OpenCV status
        opencv_status_color = "green" if self.opencv_available else "red"
        ttk.Label(control_frame, text=self.opencv_message, 
                  font=("Arial", 8), foreground=opencv_status_color).grid(row=row_offset, column=0, columnspan=2, sticky=tk.W, pady=2)
        row_offset += 1
        
        # OpenCV radio buttons
        opencv_methods = [
            ("Lanczos 4-tap", "opencv_lanczos4"),
            ("Area", "opencv_area")
        ]
        
        self.opencv_radios = []
        for i, (text, value) in enumerate(opencv_methods):
            status = self.methods_status.get(value, {}).get('available', False)
            radio = ttk.Radiobutton(control_frame, text=text, variable=self.method_var, 
                                   value=value, state=tk.DISABLED if not status else tk.NORMAL)
            radio.grid(row=row_offset+i, column=0, columnspan=2, sticky=tk.W, pady=1)
            self.opencv_radios.append(radio)
        
        row_offset += len(opencv_methods)
        
        # Separator before Advanced methods
        ttk.Separator(control_frame, orient=tk.HORIZONTAL).grid(row=row_offset, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        row_offset += 1
        
        # Advanced methods section (always available)
        ttk.Label(control_frame, text="Advanced Methods:", font=("Arial", 9, "bold"), foreground="green").grid(row=row_offset, column=0, columnspan=2, sticky=tk.W, pady=(5, 2))
        row_offset += 1
        
        advanced_methods = [
            ("Multi-pass", "multipass"),
            ("Sharpening", "sharpening"),
            ("Multi-pass + Sharpening", "multipass_sharpening")
        ]
        
        for i, (text, value) in enumerate(advanced_methods):
            ttk.Radiobutton(control_frame, text=text, variable=self.method_var, 
                           value=value).grid(row=row_offset+i, column=0, columnspan=2, sticky=tk.W, pady=1)
        
        row_offset += len(advanced_methods)
        
        # Separator before AI methods
        ttk.Separator(control_frame, orient=tk.HORIZONTAL).grid(row=row_offset, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        row_offset += 1
        
        # AI methods section
        ttk.Label(control_frame, text="AI Methods:", font=("Arial", 9, "bold"), foreground="purple").grid(row=row_offset, column=0, columnspan=2, sticky=tk.W, pady=(5, 2))
        row_offset += 1
        
        # AI methods with individual status
        ai_methods = [
            ("Real-ESRGAN", "realesrgan", self.ai_available, self.ai_message),
            ("ESRGAN", "esrgan", self.esrgan_available, self.esrgan_message),
            ("Waifu2x", "waifu2x", self.waifu2x_available, self.waifu2x_message)
        ]
        
        self.ai_radios = []
        for i, (text, value, available, message) in enumerate(ai_methods):
            status_color = "green" if available else "red"
            ttk.Label(control_frame, text=f"  {message}", 
                      font=("Arial", 7), foreground=status_color).grid(row=row_offset, column=0, columnspan=2, sticky=tk.W, pady=0)
            row_offset += 1
            
            radio = ttk.Radiobutton(control_frame, text=text, variable=self.method_var, 
                                   value=value, state=tk.DISABLED if not available else tk.NORMAL)
            radio.grid(row=row_offset, column=0, columnspan=2, sticky=tk.W, pady=1)
            self.ai_radios.append(radio)
            row_offset += 1
        
        # Separator
        ttk.Separator(control_frame, orient=tk.HORIZONTAL).grid(row=row_offset, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        # Process button
        row_offset += 1
        self.process_button = ttk.Button(control_frame, text="Upscale Gambar", 
                                        command=self.process_image, state=tk.DISABLED)
        self.process_button.grid(row=row_offset, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        # Progress bar
        row_offset += 1
        self.progress = ttk.Progressbar(control_frame, mode='indeterminate')
        self.progress.grid(row=row_offset, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Save button
        row_offset += 1
        self.save_button = ttk.Button(control_frame, text="Simpan Gambar", 
                                     command=self.save_image, state=tk.DISABLED)
        self.save_button.grid(row=row_offset, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        # Right panel - Preview
        preview_frame = ttk.LabelFrame(main_frame, text="Preview", padding="10")
        preview_frame.grid(row=1, column=1, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(1, weight=1)
        
        # Original image preview
        original_frame = ttk.Frame(preview_frame)
        original_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(original_frame, text="Gambar Asli:", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky=tk.W)
        self.original_preview_label = ttk.Label(original_frame, text="Tidak ada gambar", 
                                                background="lightgray", anchor=tk.CENTER)
        self.original_preview_label.grid(row=1, column=0, pady=5)
        
        # Upscaled image preview
        upscaled_frame = ttk.Frame(preview_frame)
        upscaled_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        ttk.Label(upscaled_frame, text="Gambar Hasil Upscale:", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky=tk.W)
        self.upscaled_preview_label = ttk.Label(upscaled_frame, text="Belum ada hasil", 
                                                background="lightgray", anchor=tk.CENTER)
        self.upscaled_preview_label.grid(row=1, column=0, pady=5, sticky=(tk.W, tk.E, tk.N, tk.S))
        
    def load_image(self):
        """Load image file"""
        file_path = filedialog.askopenfilename(
            title="Pilih Gambar",
            filetypes=[
                ("All Images", "*.png *.jpg *.jpeg *.webp *.bmp *.tiff *.tif"),
                ("PNG", "*.png"),
                ("JPEG", "*.jpg *.jpeg"),
                ("WEBP", "*.webp"),
                ("BMP", "*.bmp"),
                ("TIFF", "*.tiff *.tif"),
                ("All Files", "*.*")
            ]
        )
        
        if file_path:
            try:
                # Validate format
                if not ImageProcessor.validate_format(file_path):
                    messagebox.showerror("Error", 
                                       f"Format file tidak didukung.\nFormat yang didukung: {', '.join(ImageProcessor.SUPPORTED_FORMATS)}")
                    return
                
                # Load image
                self.input_image_path = file_path
                self.original_image = Image.open(file_path)
                
                # Display file info
                file_name = os.path.basename(file_path)
                self.file_label.config(text=f"File: {file_name}")
                
                # Get image info
                info = ImageProcessor.get_image_info(file_path)
                info_text = f"Ukuran: {info['width']} x {info['height']} px\n"
                info_text += f"Format: {info['format']}\n"
                info_text += f"Mode: {info['mode']}\n"
                file_size_mb = info['file_size'] / (1024 * 1024)
                info_text += f"Ukuran File: {file_size_mb:.2f} MB"
                self.info_label.config(text=info_text)
                
                # Display preview
                self.display_preview(self.original_image, self.original_preview_label)
                
                # Enable process button
                self.process_button.config(state=tk.NORMAL)
                self.upscaled_image = None
                self.save_button.config(state=tk.DISABLED)
                self.upscaled_preview_label.config(image='', text="Belum ada hasil")
                
            except Exception as e:
                messagebox.showerror("Error", f"Gagal memuat gambar: {str(e)}")
    
    def display_preview(self, image, label):
        """Display image preview in label"""
        try:
            # Resize for preview while maintaining aspect ratio
            preview_image = image.copy()
            preview_image.thumbnail(self.preview_size, Image.LANCZOS)
            
            # Convert to PhotoImage
            photo = ImageTk.PhotoImage(preview_image)
            
            # Update label
            label.config(image=photo, text="")
            label.image = photo  # Keep a reference
            
        except Exception as e:
            label.config(text=f"Error: {str(e)}")
    
    def process_image(self):
        """Process image upscaling"""
        if not self.input_image_path or not self.original_image:
            messagebox.showwarning("Warning", "Silakan pilih gambar terlebih dahulu")
            return
        
        try:
            # Get target resolution
            target_width = int(self.width_var.get())
            target_height = int(self.height_var.get())
            
            # Validate
            is_valid, message = ImageProcessor.validate_resolution(target_width, target_height)
            if not is_valid:
                messagebox.showerror("Error", message)
                return
            
            # Get settings
            method = self.method_var.get()
            preserve_aspect_ratio = self.aspect_ratio_var.get()
            
            # Disable button and start progress
            self.process_button.config(state=tk.DISABLED)
            self.progress.start()
            
            # Process in separate thread to avoid freezing UI
            def process():
                try:
                    # Upscale image
                    self.upscaled_image = ImageProcessor.upscale_image(
                        self.input_image_path,
                        target_width,
                        target_height,
                        method=method,
                        preserve_aspect_ratio=preserve_aspect_ratio
                    )
                    
                    # Update UI in main thread
                    self.root.after(0, self.update_preview)
                    
                except Exception as e:
                    self.root.after(0, lambda: messagebox.showerror("Error", f"Gagal memproses gambar: {str(e)}"))
                    self.root.after(0, self.processing_done)
            
            thread = threading.Thread(target=process, daemon=True)
            thread.start()
            
        except ValueError as e:
            messagebox.showerror("Error", f"Input tidak valid: {str(e)}")
            self.processing_done()
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
            self.processing_done()
    
    def update_preview(self):
        """Update preview after processing"""
        if self.upscaled_image:
            self.display_preview(self.upscaled_image, self.upscaled_preview_label)
            
            # Show result info
            width, height = self.upscaled_image.size
            info_text = f"Hasil: {width} x {height} px"
            self.upscaled_preview_label.config(text=info_text)
            
            # Enable save button
            self.save_button.config(state=tk.NORMAL)
        
        self.processing_done()
    
    def processing_done(self):
        """Called when processing is complete"""
        self.progress.stop()
        self.process_button.config(state=tk.NORMAL)
    
    def save_image(self):
        """Save upscaled image"""
        if not self.upscaled_image:
            messagebox.showwarning("Warning", "Tidak ada gambar untuk disimpan")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Simpan Gambar",
            defaultextension=".png",
            filetypes=[
                ("PNG", "*.png"),
                ("JPEG", "*.jpg"),
                ("WEBP", "*.webp"),
                ("BMP", "*.bmp"),
                ("TIFF", "*.tiff"),
                ("All Files", "*.*")
            ]
        )
        
        if file_path:
            try:
                ImageProcessor.save_image(self.upscaled_image, file_path)
                messagebox.showinfo("Success", f"Gambar berhasil disimpan ke:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menyimpan gambar: {str(e)}")


def main():
    """Main function to run the GUI"""
    root = tk.Tk()
    app = ImageUpscaleGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

