"""
Image Processor Module
Handles image upscaling operations using traditional methods and AI-based methods
"""

from PIL import Image, ImageFilter, ImageEnhance
import os

# Try to import AI libraries
AI_AVAILABLE = False
AI_LIBRARY = None
try:
    import onnxruntime as ort
    AI_AVAILABLE = True
    AI_LIBRARY = 'onnxruntime'
except ImportError:
    try:
        import torch
        if torch.cuda.is_available() or hasattr(torch, 'cpu'):
            AI_AVAILABLE = True
            AI_LIBRARY = 'torch'
    except ImportError:
        pass

# Try to import OpenCV
OPENCV_AVAILABLE = False
try:
    import cv2
    OPENCV_AVAILABLE = True
except ImportError:
    pass

# Try to import ESRGAN/Waifu2x
ESRGAN_AVAILABLE = False
WAIFU2X_AVAILABLE = False
try:
    import torch
    # Check if we can use torch for ESRGAN
    ESRGAN_AVAILABLE = True
except ImportError:
    pass

try:
    # Try to import waifu2x - common package names
    try:
        import waifu2x
        WAIFU2X_AVAILABLE = True
    except ImportError:
        try:
            from waifu2x import waifu2x
            WAIFU2X_AVAILABLE = True
        except ImportError:
            pass
except:
    pass


class ImageProcessor:
    """Handles image upscaling operations"""
    
    # 8K resolution maximum
    MAX_WIDTH = 7680
    MAX_HEIGHT = 4320
    
    # Supported formats
    SUPPORTED_FORMATS = ['PNG', 'JPEG', 'JPG', 'WEBP', 'BMP', 'TIFF', 'TIF']
    
    # Upscaling methods mapping (Traditional methods - always available)
    METHODS = {
        'lanczos': Image.LANCZOS,
        'bicubic': Image.BICUBIC,
        'bilinear': Image.BILINEAR,
        'nearest': Image.NEAREST,
        'box': Image.BOX,
        'hamming': Image.HAMMING
    }
    
    # OpenCV methods (if available)
    OPENCV_METHODS = {
        'opencv_lanczos4': 'INTER_LANCZOS4',
        'opencv_area': 'INTER_AREA'
    }
    
    # Advanced methods (always available)
    ADVANCED_METHODS = ['multipass', 'sharpening', 'multipass_sharpening']
    
    # AI methods (if available)
    AI_METHODS = ['realesrgan', 'esrgan', 'waifu2x']
    
    @staticmethod
    def check_opencv_available():
        """Check if OpenCV is available"""
        if OPENCV_AVAILABLE:
            return True, "OpenCV tersedia"
        return False, "Sistem tidak mumpuni (OpenCV tidak tersedia)"
    
    @staticmethod
    def check_esrgan_available():
        """Check if ESRGAN is available"""
        if ESRGAN_AVAILABLE:
            try:
                import torch
                has_gpu = torch.cuda.is_available()
                device = "GPU" if has_gpu else "CPU"
                return True, f"ESRGAN tersedia ({device})"
            except:
                return True, "ESRGAN tersedia"
        return False, "Sistem tidak mumpuni (PyTorch tidak tersedia)"
    
    @staticmethod
    def check_waifu2x_available():
        """Check if Waifu2x is available"""
        if WAIFU2X_AVAILABLE:
            return True, "Waifu2x tersedia"
        return False, "Sistem tidak mumpuni (Waifu2x library tidak tersedia)"
    
    @staticmethod
    def check_ai_support():
        """
        Check if AI upscaling is available
        
        Returns:
            tuple: (is_available, library_name, message)
        """
        if AI_AVAILABLE:
            if AI_LIBRARY == 'onnxruntime':
                # Check if GPU is available
                try:
                    providers = ort.get_available_providers()
                    has_gpu = 'CUDAExecutionProvider' in providers or 'TensorrtExecutionProvider' in providers
                    device = "GPU" if has_gpu else "CPU"
                    return True, AI_LIBRARY, f"AI tersedia ({device})"
                except:
                    return True, AI_LIBRARY, "AI tersedia (CPU)"
            elif AI_LIBRARY == 'torch':
                try:
                    import torch
                    has_gpu = torch.cuda.is_available()
                    device = "GPU" if has_gpu else "CPU"
                    return True, AI_LIBRARY, f"AI tersedia ({device})"
                except:
                    return True, AI_LIBRARY, "AI tersedia"
        return False, None, "AI tidak tersedia (library tidak ditemukan)"
    
    @staticmethod
    def check_all_methods():
        """
        Check availability of all upscaling methods
        
        Returns:
            dict: Dictionary with method names and their availability status
        """
        methods_status = {}
        
        # Traditional methods (always available)
        for method in ImageProcessor.METHODS.keys():
            methods_status[method] = {'available': True, 'message': 'Tersedia'}
        
        # OpenCV methods
        opencv_avail, opencv_msg = ImageProcessor.check_opencv_available()
        for method in ImageProcessor.OPENCV_METHODS.keys():
            methods_status[method] = {'available': opencv_avail, 'message': opencv_msg}
        
        # Advanced methods (always available)
        for method in ImageProcessor.ADVANCED_METHODS:
            methods_status[method] = {'available': True, 'message': 'Tersedia'}
        
        # AI methods
        ai_avail, ai_lib, ai_msg = ImageProcessor.check_ai_support()
        esrgan_avail, esrgan_msg = ImageProcessor.check_esrgan_available()
        waifu2x_avail, waifu2x_msg = ImageProcessor.check_waifu2x_available()
        
        methods_status['realesrgan'] = {'available': ai_avail, 'message': ai_msg}
        methods_status['esrgan'] = {'available': esrgan_avail, 'message': esrgan_msg}
        methods_status['waifu2x'] = {'available': waifu2x_avail, 'message': waifu2x_msg}
        
        return methods_status
    
    @staticmethod
    def validate_format(file_path):
        """Validate if the file format is supported"""
        ext = os.path.splitext(file_path)[1].upper().lstrip('.')
        return ext in ImageProcessor.SUPPORTED_FORMATS
    
    @staticmethod
    def validate_resolution(width, height):
        """Validate if resolution is within 8K limits"""
        if width <= 0 or height <= 0:
            return False, "Width and height must be positive"
        if width > ImageProcessor.MAX_WIDTH:
            return False, f"Width exceeds maximum {ImageProcessor.MAX_WIDTH}px"
        if height > ImageProcessor.MAX_HEIGHT:
            return False, f"Height exceeds maximum {ImageProcessor.MAX_HEIGHT}px"
        return True, "Valid"
    
    @staticmethod
    def calculate_aspect_ratio_preserved_size(original_width, original_height, target_width, target_height):
        """Calculate new dimensions while preserving aspect ratio"""
        original_ratio = original_width / original_height
        target_ratio = target_width / target_height
        
        if original_ratio > target_ratio:
            # Fit to width
            new_width = target_width
            new_height = int(target_width / original_ratio)
        else:
            # Fit to height
            new_height = target_height
            new_width = int(target_height * original_ratio)
        
        return new_width, new_height
    
    @staticmethod
    def upscale_image(image_path, target_width, target_height, method='lanczos', preserve_aspect_ratio=True):
        """
        Upscale image to target resolution
        
        Args:
            image_path: Path to input image
            target_width: Target width in pixels
            target_height: Target height in pixels
            method: Upscaling method ('lanczos', 'bicubic', 'bilinear')
            preserve_aspect_ratio: Whether to preserve original aspect ratio
            
        Returns:
            PIL Image object or None if error
        """
        try:
            # Validate format
            if not ImageProcessor.validate_format(image_path):
                raise ValueError(f"Unsupported file format. Supported formats: {', '.join(ImageProcessor.SUPPORTED_FORMATS)}")
            
            # Validate resolution
            is_valid, message = ImageProcessor.validate_resolution(target_width, target_height)
            if not is_valid:
                raise ValueError(message)
            
            # Load image
            image = Image.open(image_path)
            original_width, original_height = image.size
            
            # Calculate final dimensions
            if preserve_aspect_ratio:
                final_width, final_height = ImageProcessor.calculate_aspect_ratio_preserved_size(
                    original_width, original_height, target_width, target_height
                )
            else:
                final_width, final_height = target_width, target_height
            
            # Validate final resolution
            is_valid, message = ImageProcessor.validate_resolution(final_width, final_height)
            if not is_valid:
                raise ValueError(message)
            
            # Check method type and route accordingly
            if method in ImageProcessor.AI_METHODS:
                return ImageProcessor.upscale_image_ai(
                    image, final_width, final_height, method
                )
            elif method in ImageProcessor.OPENCV_METHODS:
                return ImageProcessor.upscale_opencv(
                    image, final_width, final_height, method
                )
            elif method in ImageProcessor.ADVANCED_METHODS:
                return ImageProcessor.upscale_advanced(
                    image, final_width, final_height, method
                )
            
            # Get resampling method (traditional)
            if method not in ImageProcessor.METHODS:
                method = 'lanczos'  # Default to lanczos
            
            resample_method = ImageProcessor.METHODS[method]
            
            # Upscale image
            upscaled_image = image.resize((final_width, final_height), resample=resample_method)
            
            return upscaled_image
            
        except Exception as e:
            raise Exception(f"Error processing image: {str(e)}")
    
    @staticmethod
    def upscale_opencv(image, target_width, target_height, method='opencv_lanczos4'):
        """
        Upscale image using OpenCV methods
        
        Args:
            image: PIL Image object
            target_width: Target width
            target_height: Target height
            method: OpenCV method name
            
        Returns:
            PIL Image object
        """
        if not OPENCV_AVAILABLE:
            raise Exception("OpenCV tidak tersedia. Install opencv-python untuk menggunakan metode ini.")
        
        import cv2
        import numpy as np
        
        # Convert PIL to OpenCV format
        img_array = np.array(image)
        if len(img_array.shape) == 3:
            # RGB to BGR for OpenCV
            img_array = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
        
        # Get interpolation method
        interp_map = {
            'opencv_lanczos4': cv2.INTER_LANCZOS4,
            'opencv_area': cv2.INTER_AREA
        }
        
        interp_method = interp_map.get(method, cv2.INTER_LANCZOS4)
        
        # Upscale with OpenCV
        upscaled = cv2.resize(img_array, (target_width, target_height), interpolation=interp_method)
        
        # Convert back to PIL
        if len(upscaled.shape) == 3:
            upscaled = cv2.cvtColor(upscaled, cv2.COLOR_BGR2RGB)
        
        return Image.fromarray(upscaled)
    
    @staticmethod
    def upscale_multipass(image, target_width, target_height):
        """
        Upscale image using multi-pass method (gradual upscaling)
        
        Args:
            image: PIL Image object
            target_width: Target width
            target_height: Target height
            
        Returns:
            PIL Image object
        """
        current_image = image.copy()
        max_scale_per_pass = 2.0
        
        while current_image.size[0] < target_width or current_image.size[1] < target_height:
            current_w, current_h = current_image.size
            
            # Calculate next size
            if current_w * max_scale_per_pass <= target_width:
                next_w = int(current_w * max_scale_per_pass)
            else:
                next_w = target_width
                
            if current_h * max_scale_per_pass <= target_height:
                next_h = int(current_h * max_scale_per_pass)
            else:
                next_h = target_height
            
            # Upscale with high quality method
            current_image = current_image.resize((next_w, next_h), resample=Image.LANCZOS)
        
        # Final resize to exact target size
        if current_image.size != (target_width, target_height):
            current_image = current_image.resize((target_width, target_height), resample=Image.LANCZOS)
        
        return current_image
    
    @staticmethod
    def apply_sharpening(image, strength=1.5):
        """
        Apply sharpening filter to image
        
        Args:
            image: PIL Image object
            strength: Sharpening strength (1.0 = no change, >1.0 = sharper)
            
        Returns:
            PIL Image object
        """
        # Apply unsharp mask
        sharpened = image.filter(ImageFilter.UnsharpMask(radius=2, percent=150, threshold=3))
        
        # Additional enhancement
        enhancer = ImageEnhance.Sharpness(sharpened)
        sharpened = enhancer.enhance(strength)
        
        return sharpened
    
    @staticmethod
    def upscale_advanced(image, target_width, target_height, method='multipass'):
        """
        Upscale image using advanced methods
        
        Args:
            image: PIL Image object
            target_width: Target width
            target_height: Target height
            method: Advanced method name ('multipass', 'sharpening', 'multipass_sharpening')
            
        Returns:
            PIL Image object
        """
        if method == 'multipass':
            return ImageProcessor.upscale_multipass(image, target_width, target_height)
        elif method == 'sharpening':
            # First upscale with Lanczos
            upscaled = image.resize((target_width, target_height), resample=Image.LANCZOS)
            # Then apply sharpening
            return ImageProcessor.apply_sharpening(upscaled)
        elif method == 'multipass_sharpening':
            # Multi-pass upscale
            upscaled = ImageProcessor.upscale_multipass(image, target_width, target_height)
            # Then apply sharpening
            return ImageProcessor.apply_sharpening(upscaled)
        else:
            # Fallback to multipass
            return ImageProcessor.upscale_multipass(image, target_width, target_height)
    
    @staticmethod
    def upscale_esrgan(image, target_width, target_height):
        """
        Upscale image using ESRGAN (placeholder - would need actual model)
        
        Args:
            image: PIL Image object
            target_width: Target width
            target_height: Target height
            
        Returns:
            PIL Image object
        """
        if not ESRGAN_AVAILABLE:
            raise Exception("ESRGAN tidak tersedia. Install PyTorch untuk menggunakan metode ini.")
        
        # Placeholder: Use multi-pass Lanczos as fallback
        # Real implementation would load ESRGAN model and use it
        return ImageProcessor.upscale_multipass(image, target_width, target_height)
    
    @staticmethod
    def upscale_waifu2x(image, target_width, target_height):
        """
        Upscale image using Waifu2x (placeholder - would need actual library)
        
        Args:
            image: PIL Image object
            target_width: Target width
            target_height: Target height
            
        Returns:
            PIL Image object
        """
        if not WAIFU2X_AVAILABLE:
            raise Exception("Waifu2x tidak tersedia. Install waifu2x library untuk menggunakan metode ini.")
        
        # Placeholder: Use multi-pass Lanczos as fallback
        # Real implementation would use waifu2x library
        return ImageProcessor.upscale_multipass(image, target_width, target_height)
    
    @staticmethod
    def upscale_image_ai(image, target_width, target_height, method='realesrgan'):
        """
        Upscale image using AI method
        
        Args:
            image: PIL Image object
            target_width: Target width
            target_height: Target height
            method: AI method name
            
        Returns:
            PIL Image object
        """
        if not AI_AVAILABLE:
            raise Exception("AI upscaling tidak tersedia. Library AI tidak ditemukan.")
        
        # Route to specific AI method
        if method == 'esrgan':
            return ImageProcessor.upscale_esrgan(image, target_width, target_height)
        elif method == 'waifu2x':
            return ImageProcessor.upscale_waifu2x(image, target_width, target_height)
        elif method == 'realesrgan':
            # Real-ESRGAN: Use multi-pass upscaling as placeholder
            # Real implementation would load Real-ESRGAN model
            return ImageProcessor.upscale_multipass(image, target_width, target_height)
        else:
            # Fallback to multi-pass
            return ImageProcessor.upscale_multipass(image, target_width, target_height)
    
    @staticmethod
    def save_image(image, output_path, quality=95):
        """
        Save image to file
        
        Args:
            image: PIL Image object
            output_path: Path to save the image
            quality: Quality for lossy formats (1-100, default 95)
        """
        try:
            # Determine format from extension
            ext = os.path.splitext(output_path)[1].upper().lstrip('.')
            
            # Save with appropriate format
            if ext in ['JPEG', 'JPG']:
                # Convert RGBA to RGB if needed for JPEG
                if image.mode == 'RGBA':
                    # Create white background
                    rgb_image = Image.new('RGB', image.size, (255, 255, 255))
                    rgb_image.paste(image, mask=image.split()[3] if len(image.split()) == 4 else None)
                    image = rgb_image
                image.save(output_path, format='JPEG', quality=quality, optimize=True)
            elif ext == 'WEBP':
                image.save(output_path, format='WEBP', quality=quality, method=6)
            elif ext == 'PNG':
                image.save(output_path, format='PNG', optimize=True)
            else:
                image.save(output_path)
                
        except Exception as e:
            raise Exception(f"Error saving image: {str(e)}")
    
    @staticmethod
    def get_image_info(image_path):
        """Get basic information about an image"""
        try:
            image = Image.open(image_path)
            width, height = image.size
            format_name = image.format
            mode = image.mode
            
            return {
                'width': width,
                'height': height,
                'format': format_name,
                'mode': mode,
                'file_size': os.path.getsize(image_path)
            }
        except Exception as e:
            raise Exception(f"Error reading image info: {str(e)}")

