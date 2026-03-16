import os
import subprocess
import webbrowser


def program_exists(path):
    return os.path.exists(path)


def run_os_command(text):

    text = text.lower()

    # OPEN YOUTUBE
    if "open youtube" in text:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube."

    # OPEN GOOGLE
    if "open google" in text:
        webbrowser.open("https://google.com")
        return "Opening Google."

    # OPEN CHROME
    if "open chrome" in text:

        chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

        if program_exists(chrome_path):
            subprocess.Popen(chrome_path)
            return "Opening Chrome."
        else:
            return "Chrome is not installed on this device."

    # OPEN FIREFOX
    if "open firefox" in text:

        firefox_path = r"C:\Program Files\Mozilla Firefox\firefox.exe"

        if program_exists(firefox_path):
            subprocess.Popen(firefox_path)
            return "Opening Firefox."
        else:
            return "Firefox is not installed on this device."

    # PLAY MUSIC
    if "play music" in text:

        music_folder = r"C:\Users\Sanyam\Music"

        if os.path.exists(music_folder):

            songs = os.listdir(music_folder)

            if songs:
                os.startfile(os.path.join(music_folder, songs[0]))
                return "Playing music."

        return "I could not find music on your device."

    # OPEN DOWNLOADS
    if "open downloads" in text:

        downloads = r"C:\Users\Sanyam\Downloads"

        if os.path.exists(downloads):
            os.startfile(downloads)
            return "Opening downloads folder."

        return "Downloads folder not found."

    # OPEN DESKTOP
    if "open desktop" in text:

        desktop = r"C:\Users\Sanyam\Desktop"

        if os.path.exists(desktop):
            os.startfile(desktop)
            return "Opening desktop."

        return "Desktop folder not found."

    return None