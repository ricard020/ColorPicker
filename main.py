from src.gui.app import main

if __name__ == "__main__":
    import ctypes
    try:
        myappid = 'com.lucianoalcazar.colorpicker.2.5' # Unique application ID
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
    except Exception:
        pass
    main()
