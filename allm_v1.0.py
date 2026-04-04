# -*- coding: utf-8 -*-
import os
import sys
import warnings

warnings.filterwarnings("ignore")
os.environ['KMP_DUPLICATE_LIB_OK'] = 'TRUE'
os.environ["TORCH_LOG_LEVEL"] = "ERROR"

import wave
import pyaudio
import numpy as np
import ollama
import pyttsx3
from faster_whisper import WhisperModel
from UIProgram.uimain import *
from PyQt5.QtWidgets import QApplication, QMainWindow, QFileDialog
from PyQt5.QtCore import Qt, QUrl, QTimer, QThread, pyqtSignal
from PyQt5.QtMultimedia import QMediaContent, QMediaPlayer

# AI 后台线程
class AIWorker(QThread):
    task_finish = pyqtSignal(str)

    def __init__(self, prompt):
        super().__init__()
        self.prompt = prompt

    def run(self):
        result = ""
        try:
            response = ollama.generate(
                model="llama3.2:3b",
                prompt=self.prompt
            )
            result = response.get("response", "AI 没有返回内容")
        except Exception as e:
            result = f"模型启动失败，请确保Ollama已打开"

        self.task_finish.emit(result)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.player = QMediaPlayer(self)
        self.player.setVideoOutput(self.ui.video_widget)
        self.player.setVolume(self.ui.volume_slider.value())

        self.progress_timer = QTimer(self)
        self.progress_timer.timeout.connect(self.update_progress)
        self.progress_timer.start(1000)

        self.player.stateChanged.connect(self.update_video_buttons)
        self.player.durationChanged.connect(self.update_duration)
        self.player.positionChanged.connect(self.update_position)
        self.ui.progress_bar.sliderMoved.connect(self.set_position)
        self.ui.volume_slider.valueChanged.connect(self.set_volume)

        self.ui.play_btn.clicked.connect(self.toggle_play)
        self.ui.stop_btn.clicked.connect(self.stop_video)
        self.ui.open_btn.clicked.connect(self.open_file)
        self.ui.but_1.clicked.connect(self.get_text)
        self.ui.but_2.clicked.connect(self.get_audio)

        self.channels = 1
        self.chunk = 1024
        self.sample_rate = 44100
        self.time_count = 5
        self.audio_data = []

        self.model_size = r"D:\LLM_Code\LLM_code\model\small"
        self.model = WhisperModel(
            model_size_or_path=self.model_size,
            device="cuda",
            compute_type="float16",
            local_files_only=True
        )

        self.ai_thread = None

    def get_text(self):
        text = self.ui.text_2.toPlainText().strip()
        if not text:
            return

        self.ui.but_1.setEnabled(False)
        self.ui.text_1.setText("🧠 AI 思考中...")

        self.ai_thread = AIWorker(text)
        self.ai_thread.task_finish.connect(self.on_ai_finish)
        self.ai_thread.start()

    def on_ai_finish(self, result):
        self.ui.text_1.setText(result)
        self.ui.but_1.setEnabled(True)
        try:
            engine = pyttsx3.init()
            engine.setProperty("rate", 150)
            engine.say(result)
            engine.runAndWait()
        except:
            pass

    def get_audio(self):
        self.audio_data = []
        audio = pyaudio.PyAudio()
        stream = audio.open(
            format=pyaudio.paInt16,
            channels=self.channels,
            rate=self.sample_rate,
            input=True,
            frames_per_buffer=self.chunk
        )

        for i in range(int(self.sample_rate / self.chunk * self.time_count)):
            if i % 43 == 0:
                self.ui.but_2.setText(f"录制中：{i//43}s")
            self.audio_data.append(stream.read(self.chunk))
            QtWidgets.QApplication.processEvents()

        stream.stop_stream()
        stream.close()
        audio.terminate()

        with wave.open("output.wav", 'wb') as wf:
            wf.setnchannels(self.channels)
            wf.setsampwidth(2)
            wf.setframerate(self.sample_rate)
            wf.writeframes(b''.join(self.audio_data))

        self.data_processing()
        self.ui.but_2.setText("语音输入")

    def data_processing(self):
        segments, _ = self.model.transcribe(
            "output.wav",
            language="zh",
            vad_filter=True
        )
        text = "".join([seg.text for seg in segments])
        self.ui.text_2.setText(text)

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "打开视频", "", "*.mp4 *.avi *.mkv")
        if path:
            self.player.setMedia(QMediaContent(QUrl.fromLocalFile(path)))
            self.player.play()
            self.player.pause()

    def toggle_play(self):
        if self.player.state() == QMediaPlayer.PlayingState:
            self.player.pause()
            self.ui.play_btn.setText("播放")
        else:
            self.player.play()
            self.ui.play_btn.setText("暂停")

    def stop_video(self):
        self.player.stop()
        self.ui.play_btn.setText("播放")
        self.ui.progress_bar.setValue(0)

    def update_video_buttons(self, state):
        self.ui.play_btn.setText("暂停" if state == QMediaPlayer.PlayingState else "播放")

    def update_duration(self, duration):
        self.ui.progress_bar.setRange(0, duration)

    def update_position(self, pos):
        if not self.ui.progress_bar.isSliderDown():
            self.ui.progress_bar.setValue(pos)

    def set_position(self, pos):
        self.player.setPosition(pos)

    def update_progress(self):
        if self.player.state() == QMediaPlayer.PlayingState:
            self.ui.progress_bar.setValue(self.player.position())

    def set_volume(self, value):
        self.player.setVolume(value)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())