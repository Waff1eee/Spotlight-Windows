import sys
import keyboard
from PyQt6.QtWidgets import QApplication, QSystemTrayIcon, QMenu
from PyQt6.QtGui import QIcon, QAction
from PyQt6.QtCore import QObject, pyqtSignal
from PyQt6.QtWidgets import QApplication
from qtawesome import icon as qta_icon

from ui.main_window import MainWindow
from ui.settings_window import SettingsWindow
from core.settings import load_settings, save_settings

class HotkeyListener(QObject):
    triggered = pyqtSignal()

    def __init__(self, initial_hotkey="ctrl+shift+space"):
        super().__init__()
        self.current_hotkey = initial_hotkey
        self.register_hotkey(initial_hotkey)

    def register_hotkey(self, hotkey):
        try:
            # Unregister old if exists
            try:
                keyboard.remove_hotkey(self.current_hotkey)
            except:
                pass
                
            self.current_hotkey = hotkey
            keyboard.add_hotkey(hotkey, self.on_hotkey)
            print(f"Hotkey registered: {hotkey}")
        except Exception as e:
            print(f"Error registering hotkey: {e}")

    def on_hotkey(self):
        self.triggered.emit()

def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    
    # Load settings
    current_settings = load_settings()
    
    window = MainWindow(current_settings)
    settings_window = SettingsWindow(current_settings)
    
    # Listener needs to be initialized with loaded hotkey
    initial_hotkey = current_settings.get("hotkey", "ctrl+shift+space")
    listener = HotkeyListener(initial_hotkey)
    listener.triggered.connect(window.toggle_window)
    
    def on_settings_changed(new_settings):
        save_settings(new_settings)
        window.update_settings(new_settings)
        # Update hotkey
        new_hotkey = new_settings.get("hotkey")
        if new_hotkey and new_hotkey != listener.current_hotkey:
            listener.register_hotkey(new_hotkey)
        
    settings_window.settings_changed.connect(on_settings_changed)
    
    # System Tray
    tray_icon = QSystemTrayIcon(app)
    tray_icon.setIcon(qta_icon('fa5s.search', color='black'))
    
    tray_menu = QMenu()
    
    # Settings Action
    settings_action = QAction("Settings", app)
    settings_action.triggered.connect(lambda: settings_window.show())
    tray_menu.addAction(settings_action)
    
    # Quit Action
    quit_action = QAction("Quit", app)
    quit_action.triggered.connect(app.quit)
    tray_menu.addAction(quit_action)
    
    tray_icon.setContextMenu(tray_menu)
    tray_icon.show()
    
    print(f"Spotlight Search started. Press {initial_hotkey} to toggle.")
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
