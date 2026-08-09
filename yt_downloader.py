import customtkinter as ctk
import yt_dlp
import threading
import os
from tkinter import filedialog
import json

# Theme and style setup
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("breeze.json")


class YTDownloaderApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.config_file = "config.json"
        self.download_path = self.load_last_path()

        self.title("YT Downloader")
        self.iconbitmap("youtube.ico")
        self.geometry("500x650")
        self.resizable(False, False)

        # UI Elements
        self.label = ctk.CTkLabel(self, text="YouTube URL:", font=("Arial", 14))
        self.label.pack(pady=(20, 5))

        self.url_input = ctk.CTkEntry(self, width=400, placeholder_text="Paste YouTube link here...")
        self.url_input.pack(pady=5)

        self.format_var = ctk.StringVar(value="video")
        self.video_radio = ctk.CTkRadioButton(self, text="Video", variable=self.format_var, value="video", command=self.toggle_quality_menu)
        self.video_radio.pack(pady=5)

        self.audio_radio = ctk.CTkRadioButton(self, text="Audio Only (MP3)", variable=self.format_var, value="audio", command=self.toggle_quality_menu)
        self.audio_radio.pack(pady=5)

        self.quality_var = ctk.StringVar(value="Best")
        self.quality_label = ctk.CTkLabel(self, text="Video Quality:", font=("Arial", 12))
        self.quality_label.pack(pady=(10, 0))

        self.quality_menu = ctk.CTkOptionMenu(
            self,
            values=["Best", "1080p", "720p", "480p"],
            variable=self.quality_var
        )
        self.quality_menu.pack(pady=5)

        # Browser selector for cookies (used to bypass YouTube's bot detection)
        self.browser_var = ctk.StringVar(value="Chrome")
        self.browser_label = ctk.CTkLabel(self, text="Browser (for cookies):", font=("Arial", 12))
        self.browser_label.pack(pady=(10, 0))

        self.browser_menu = ctk.CTkOptionMenu(
            self,
            values=["Chrome", "Edge", "Firefox", "Brave", "Opera"],
            variable=self.browser_var
        )
        self.browser_menu.pack(pady=5)

        self.path_label = ctk.CTkLabel(self, text=f"Save to: {self.download_path}", font=("Arial", 10), wraplength=400)
        self.path_label.pack(pady=(10, 0))

        self.browse_btn = ctk.CTkButton(self, text="Change Folder", command=self.browse_folder, width=150)
        self.browse_btn.pack(pady=5)

        self.download_btn = ctk.CTkButton(self, text="Download", command=self.start_download_thread)
        self.download_btn.pack(pady=20)

        self.status_label = ctk.CTkLabel(self, text="", font=("Arial", 12))
        self.status_label.pack(pady=5)

        self.playlist_label = ctk.CTkLabel(self, text="", font=("Arial", 12, "bold"))
        self.playlist_label.pack(pady=(10, 0))

        self.progress_bar = ctk.CTkProgressBar(self, width=450)
        self.progress_bar.pack(pady=5)
        self.progress_bar.set(0)

        self.progress_info_label = ctk.CTkLabel(self, text="", font=("Arial", 11))
        self.progress_info_label.pack(pady=(0, 10))

        self.log_box = ctk.CTkTextbox(self, width=500, height=200, state="disabled")
        self.log_box.pack(pady=10)

    def start_download_thread(self):
        # Running in a separate thread so the GUI does not freeze
        threading.Thread(target=self.download, daemon=True).start()

    def load_last_path(self):
        default_path = os.path.join(os.path.expanduser("~"), "Downloads")
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, "r") as f:
                    data = json.load(f)
                    return data.get("last_path", default_path)
            except Exception:
                return default_path
        return default_path

    def save_last_path(self, path):
        with open(self.config_file, "w") as f:
            json.dump({"last_path": path}, f)

    def browse_folder(self):
        selected = filedialog.askdirectory(initialdir=self.download_path)
        if selected:
            self.download_path = selected
            self.path_label.configure(text=f"Save to: {self.download_path}")
            self.save_last_path(selected)

    def toggle_quality_menu(self):
        if self.format_var.get() == 'audio':
            self.quality_menu.configure(state="disabled")
        else:
            self.quality_menu.configure(state="normal")

    def progress_hook(self, d):
        # yt-dlp's callback comes from a background thread, so we must
        # forward it to the main thread using self.after() before touching any widget
        self.after(0, self.update_progress_ui, d)

    def update_progress_ui(self, d):
        status = d.get('status')
        info = d.get('info_dict', {}) or {}
        idx = info.get('playlist_index')
        count = info.get('n_entries') or info.get('playlist_count')

        if idx and count:
            self.playlist_label.configure(text=f"Video {idx} of {count}")

        if status == 'downloading':
            # Figure out whether the current stream being downloaded is
            # the video-only part or the audio-only part, so we can show
            # a clearer status message to the user
            vcodec = info.get('vcodec')
            acodec = info.get('acodec')
            has_video = vcodec and vcodec != 'none'
            has_audio = acodec and acodec != 'none'

            if has_video and not has_audio:
                stream_label = "Downloading video stream..."
            elif has_audio and not has_video:
                stream_label = "Downloading audio stream..."
            else:
                stream_label = "Downloading..."
            self.status_label.configure(text=stream_label, text_color="orange")

            total = d.get('total_bytes') or d.get('total_bytes_estimate') or 0
            downloaded = d.get('downloaded_bytes', 0)
            percent = (downloaded / total) if total else 0
            self.progress_bar.set(percent)

            speed = d.get('speed')
            eta = d.get('eta')
            speed_str = f"{speed / 1024 / 1024:.2f} MB/s" if speed else "..."
            eta_str = f"{eta}s" if eta is not None else "..."
            downloaded_mb = downloaded / 1024 / 1024
            total_mb = (total / 1024 / 1024) if total else 0
            percent_str = f"{percent * 100:.1f}%"

            self.progress_info_label.configure(
                text=f"{percent_str}   |   {downloaded_mb:.1f} MB / {total_mb:.1f} MB   |   Speed: {speed_str}   |   ETA: {eta_str}"
            )

        elif status == 'error':
            self.append_log("Error on a video, skipping...")

    def postprocessor_hook(self, d):
        # This fires only when the final file is actually ready:
        # after merging video+audio (Merger) or after extracting audio (FFmpegExtractAudio).
        # Using this instead of the 'finished' status in progress_hook avoids logging
        # the same video twice (once for the video stream, once for the audio stream).
        self.after(0, self.update_postprocessor_ui, d)

    def update_postprocessor_ui(self, d):
        if d.get('status') == 'finished':
            info = d.get('info_dict', {}) or {}
            title = info.get('title', 'Video')
            self.progress_bar.set(1)
            self.append_log(f"Download complete: {title}")
            self.status_label.configure(text="Processing complete.", text_color="green")

    def append_log(self, text):
        self.log_box.configure(state="normal")
        self.log_box.insert("end", text + "\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def download(self):
        url = self.url_input.get().strip()
        if not url:
            self.status_label.configure(text="Please enter a valid URL!", text_color="red")
            return

        self.status_label.configure(text="Starting download...", text_color="orange")
        self.download_btn.configure(state="disabled")

        download_type = self.format_var.get()

        quality_choice = self.quality_var.get()
        quality_map = {
            "Best": "",
            "1080p": "[height<=1080]",
            "720p": "[height<=720]",
            "480p": "[height<=480]",
        }
        height_filter = quality_map.get(quality_choice, "")

        browser_choice = self.browser_var.get().lower()

        # Building the direct path of FFmpeg installed by ffdl
        local_app_data = os.environ.get('LOCALAPPDATA')
        ffmpeg_bin_path = os.path.join(local_app_data, 'ffmpegio', 'ffmpeg-downloader', 'ffmpeg', 'bin')

        if download_type == 'audio':
            ydl_opts = {
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'outtmpl': os.path.join(self.download_path, '%(title)s [%(id)s].%(ext)s'),
                'ffmpeg_location': ffmpeg_bin_path,  # tells yt-dlp where FFmpeg is installed
                'ignoreerrors': True,  # skip scheduled/live/unavailable videos in a playlist and keep going
                'cookiesfrombrowser': (browser_choice,),
                'sleep_interval': 3,
                'max_sleep_interval': 8,
                'download_archive': os.path.join(self.download_path, 'downloaded.txt'),
                'remote_components': {'ejs:github'},
                'progress_hooks': [self.progress_hook],
                'postprocessor_hooks': [self.postprocessor_hook],
            }
        else:
            ydl_opts = {
                'format': f'bestvideo{height_filter}+bestaudio/best',
                'outtmpl': os.path.join(self.download_path, '%(title)s [%(id)s].%(ext)s'),
                'ffmpeg_location': ffmpeg_bin_path,  # tells yt-dlp where FFmpeg is installed
                'ignoreerrors': True,  # skip scheduled/live/unavailable videos in a playlist and keep going
                'cookiesfrombrowser': (browser_choice,),
                'sleep_interval': 3,
                'max_sleep_interval': 8,
                'download_archive': os.path.join(self.download_path, 'downloaded.txt'),
                'remote_components': {'ejs:github'},
                'progress_hooks': [self.progress_hook],
                'postprocessor_hooks': [self.postprocessor_hook],
            }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            self.status_label.configure(text="Download finished successfully!", text_color="green")
        except Exception as e:
            error_text = str(e).lower()
            selected_browser = self.browser_var.get()
            if "cookie" in error_text or "could not find" in error_text or "does not support" in error_text:
                self.status_label.configure(
                    text=f"Could not access {selected_browser} cookies. Please make sure {selected_browser} "
                         f"is installed and completely closed, then try again.",
                    text_color="red"
                )
            else:
                self.status_label.configure(text="An error occurred. Check the terminal for details.", text_color="red")
            print(f"\n[Error Details]: {e}\n")
        finally:
            self.download_btn.configure(state="normal")


if __name__ == "__main__":
    app = YTDownloaderApp()
    app.mainloop()
