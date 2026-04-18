import tkinter as tk
from tkinter import ttk
import pyautogui
from PIL import Image, ImageDraw, ImageGrab, ImageTk
import pystray
from pystray import MenuItem as item
import threading
import keyboard
import pyperclip
import os
import sys
import ctypes

# Local imports
from .components import ToolTip
from ..utils.helpers import resource_path

class ColorPickerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Color Picker")
        self.root.geometry("380x160")
        self.root.resizable(False, False)
        self.root.attributes('-topmost', True)
        self.picking = False
        self.overlay = None
        self.tray_icon = None
        self.current_hex = "#000000"
        self.root.protocol("WM_DELETE_WINDOW", self.hide_window)

        style = ttk.Style()
        style.theme_use('clam')

        main_frame = ttk.Frame(root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(main_frame, text="Extractor de Colores", 
                               font=("Segoe UI", 16, "bold"))
        title_label.pack(pady=(0, 15))

        # Centered container for controls
        control_container = ttk.Frame(main_frame)
        control_container.pack(pady=10)

        self.history_preview = tk.Canvas(control_container, width=30, height=30, 
                                       bg="#000000", highlightthickness=1, 
                                       highlightbackground="#ccc")
        self.history_preview.pack(side=tk.LEFT, padx=(0, 10))
        self.tt_history = ToolTip(self.history_preview, "Ultimo color copiado")

        self.color_input = ttk.Entry(control_container, font=("Consolas", 12), 
                                     width=12, justify="center")
        self.color_input.pack(side=tk.LEFT, padx=(0, 10), ipady=5)
        self.color_input.insert(0, "#000000")
        self.tt_input = ToolTip(self.color_input, "Codigo HEX del color")

        # Load PNG icons for Tkinter
        self.icon_extract = self.load_icon_tk("assets/images/extract.png")
        self.icon_copy = self.load_icon_tk("assets/images/copy.png")

        self.extract_btn = ttk.Button(control_container, image=self.icon_extract,
                                      command=self.start_picking, takefocus=False)
        self.extract_btn.pack(side=tk.LEFT, ipady=2, ipadx=5)
        self.tt_extract = ToolTip(self.extract_btn, "extraer color")

        self.copy_btn = ttk.Button(control_container, image=self.icon_copy,
                                   command=self.copy_to_clipboard, takefocus=False)
        self.copy_btn.pack(side=tk.LEFT, padx=(10, 0), ipady=2, ipadx=5)
        self.tt_copy = ToolTip(self.copy_btn, "copiar")

        self.setup_tray_icon()
        
        # Configure window icon .ico
        try:
            self.root.iconbitmap(resource_path("assets/logo/logo-ico.ico"))
        except Exception:
            pass

        # Global Hotkey Ctrl + Space to show/hide
        keyboard.add_hotkey('ctrl+space', self.toggle_window_hotkey)
        
        # Variable to control spacebar hook
        self.space_hook = None

    def load_icon_tk(self, filename, size=(32, 32)):
        """Load icon for Tkinter"""
        path = resource_path(filename)
        try:
            img = Image.open(path).convert('RGBA')
            img = img.resize(size, Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(img)
        except Exception as e:
            print(f"Error loading icon {filename}: {e}")
            # Return a blank image or handle error gracefully
            return None

    def setup_tray_icon(self):
        menu = pystray.Menu(
            item('Mostrar', self.show_window, default=True),
            item('Acerca de', self.show_about),
            item('Salir', self.quit_app)
        )
        # Use .ico logic if possible, otherwise load image
        try:
           tray_img = Image.open(resource_path("assets/logo/logo-ico.ico"))
        except Exception:
           # Fallback or create empty image
           tray_img = Image.new('RGB', (64, 64), color = 'red')

        self.tray_icon = pystray.Icon("color_picker", tray_img, "Color Picker", menu)
        threading.Thread(target=self.tray_icon.run, daemon=True).start()

    def show_about(self):
        about_win = tk.Toplevel(self.root)
        about_win.title("Acerca de")
        about_win.geometry("320x250")
        about_win.resizable(False, False)
        about_win.attributes('-topmost', True)
        about_win.configure(bg='white')
        
        try:
            about_win.iconbitmap(resource_path("assets/logo/logo-ico.ico"))
        except Exception:
            pass

        x = self.root.winfo_x() + 50
        y = self.root.winfo_y() + 50
        about_win.geometry(f"+{x}+{y}")
        
        about_icon_img = self.load_icon_tk("assets/logo/logo-ico.ico", size=(64, 64))
        if about_icon_img:
            icon_label = tk.Label(about_win, image=about_icon_img, bg='white')
            icon_label.image = about_icon_img  # Keep reference
            icon_label.pack(pady=(15, 10))
        
        tk.Label(about_win, text="Extractor de Colores", font=("Segoe UI", 12, "bold"), 
                 bg='white', pady=5).pack()
        tk.Label(about_win, text="Version 2.5", font=("Segoe UI", 10), bg='white').pack()
        tk.Label(about_win, text="Herramienta avanzada de seleccion\nde color con soporte de iconos.", 
                 font=("Segoe UI", 9), justify=tk.CENTER, bg='white', pady=10).pack()

    def hide_window(self):
        self.root.withdraw()

    def toggle_window_hotkey(self):
        # Run in main thread
        self.root.after(0, self.check_toggle)

    def check_toggle(self):
        if self.root.state() == 'normal':
            self.hide_window()
        else:
            self.show_window()

    def show_window(self, icon=None, item=None):
        self.root.deiconify()
        self.root.attributes('-topmost', True)
        self.root.lift()
        self.root.focus_force()

    def quit_app(self, icon=None, item=None):
        self.picking = False
        try:
            keyboard.unhook_all()
        except:
            pass
        if self.tray_icon:
            self.tray_icon.stop()
        self.root.quit()
        self.root.destroy()
        os._exit(0) # Force full exit

    def start_picking(self):
        if not self.picking:
            self.picking = True
            self.extract_btn.config(state="disabled")
            self.space_hook = keyboard.on_press_key('space', self.capture_color_hotkey)
            self.root.after(100, self.create_overlay)

    def create_overlay(self):
        self.overlay = tk.Toplevel()
        self.overlay.overrideredirect(True)
        self.overlay.attributes('-topmost', True)
        self.overlay.geometry("140x65")
        self.frame_container = tk.Frame(self.overlay, bg='white', highlightthickness=1, highlightbackground="#cccccc")
        self.frame_container.pack(fill=tk.BOTH, expand=True)
        self.color_strip = tk.Frame(self.frame_container, height=40, bg="#000000")
        self.color_strip.pack(fill=tk.X)
        self.hex_label = tk.Label(self.frame_container, text="#000000", 
                                 font=("Consolas", 10, "bold"),
                                 bg='white', fg='#333333', pady=2)
        self.hex_label.pack()
        self.overlay.bind('<Escape>', self.cancel_picking)
        self.update_color()

    def update_color(self):
        if self.picking and self.overlay:
            try:
                x, y = pyautogui.position()
                screenshot = ImageGrab.grab(bbox=(x, y, x+1, y+1), all_screens=True)
                pixel_color = screenshot.getpixel((0, 0))
                hex_color = '#{:02x}{:02x}{:02x}'.format(pixel_color[0], 
                                                         pixel_color[1], 
                                                         pixel_color[2])
                self.current_hex = hex_color.upper()
                self.color_strip.config(bg=self.current_hex)
                self.hex_label.config(text=self.current_hex)
                self.overlay.geometry(f"+{x+20}+{y+20}")
                self.overlay.after(20, self.update_color)
            except Exception:
                self.cancel_picking()

    def capture_color_hotkey(self, event):
        if self.picking:
            self.root.after(0, self.perform_capture)

    def perform_capture(self):
        pyperclip.copy(self.current_hex)
        self.color_input.delete(0, tk.END)
        self.color_input.insert(0, self.current_hex)
        self.history_preview.config(bg=self.current_hex)
        self.show_copy_alert(self.current_hex)
        self.finish_picking()

    def show_copy_alert(self, text=None):
        if text is None:
            text = self.current_hex
        alert = tk.Toplevel()
        alert.overrideredirect(True)
        alert.attributes('-topmost', True)
        x, y = pyautogui.position()
        alert.geometry(f"+{x}+{y-45}")
        label = tk.Label(alert, text=f"Copiado: {text}", 
                         bg="#2ecc71", fg="white", padx=12, pady=6,
                         font=("Segoe UI", 9, "bold"))
        label.pack()
        self.root.after(1000, alert.destroy)

    def cancel_picking(self, event=None):
        self.finish_picking()

    def finish_picking(self):
        self.picking = False
        try:
            if self.space_hook:
                keyboard.unhook(self.space_hook)
                self.space_hook = None
        except:
            pass
        if self.overlay:
            self.overlay.destroy()
            self.overlay = None
        self.extract_btn.config(state="normal")
        self.root.deiconify()
        self.root.attributes('-topmost', True)

    def copy_to_clipboard(self):
        color_text = self.color_input.get()
        if color_text:
            pyperclip.copy(color_text)
            self.history_preview.config(bg=color_text)
            self.show_copy_alert(color_text)

def main():
    # Fix taskbar icon grouping
    try:
        myappid = 'com.lucianoalcazar.colorpicker.2.5' # Unique application ID
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
    except Exception:
        pass

    root = tk.Tk()
    app = ColorPickerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
