"""
AxonCam - Entry Point
"""

import sys
import os

# Ensure our src dir is on the path when running as .exe
if getattr(sys, "frozen", False):
    base_dir = sys._MEIPASS
else:
    base_dir = os.path.dirname(os.path.abspath(__file__))

sys.path.insert(0, base_dir)

import tkinter as tk
import config_manager


def run():
    root = tk.Tk()
    root.withdraw()  # Hide until ready

    if config_manager.is_first_run():
        # Show onboarding, then launch main window
        def on_onboarding_complete():
            root.after(100, launch_main)

        from onboarding import OnboardingWizard
        wizard = OnboardingWizard(root, on_complete=on_onboarding_complete)
        root.mainloop()
    else:
        launch_main_direct(root)
        root.mainloop()


def launch_main():
    # This is called from within an existing mainloop
    import importlib
    import main_window
    importlib.reload(main_window)
    win = main_window.MainWindow()
    win.mainloop()


def launch_main_direct(root):
    root.destroy()
    import main_window
    win = main_window.MainWindow()


if __name__ == "__main__":
    run()
