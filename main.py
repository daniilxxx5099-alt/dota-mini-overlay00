import sys, threading
from queue import Queue, Empty
from flask import Flask, request, jsonify
from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout

server = Flask(__name__)
updates = Queue()

@server.post("/")
def receive_gsi():
    data = request.get_json(silent=True) or {}
    hero = data.get("hero", {}).get("name")
    if hero:
        updates.put(("hero", hero))
    updates.put(("connected", True))
    return jsonify({"ok": True})

def run_server():
    server.run(host="127.0.0.1", port=53000, threaded=True, use_reloader=False)

class Overlay(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dota 2 Mini Overlay")
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool)
        self.setFixedSize(350, 220)
        self.setStyleSheet("QWidget{background:#171a22;color:#f2f4f8} QLabel#title{color:#9da8bd;font-size:11px} QLabel#hero{font-size:23px;font-weight:700} QLabel#status{color:#a7b0c0;font-size:11px} QLabel#hint{color:#c4cad5;font-size:12px}")
        layout = QVBoxLayout(self)
        top = QHBoxLayout()
        title = QLabel("DOTA 2 / MINI GUIDE"); title.setObjectName("title")
        top.addWidget(title); top.addStretch()
        self.status = QLabel("● ОЖИДАНИЕ DOTA 2"); self.status.setObjectName("status")
        top.addWidget(self.status); layout.addLayout(top)
        self.hero = QLabel("Герой не определён"); self.hero.setObjectName("hero")
        layout.addWidget(self.hero)
        self.hint = QLabel("Запусти Dota 2 и зайди в матч.\nКогда игра отправит данные, герой появится здесь.")
        self.hint.setObjectName("hint"); self.hint.setWordWrap(True); layout.addWidget(self.hint)
        layout.addStretch()
        footer = QLabel("Прототип 0.1 • Автоопределение через GSI"); footer.setObjectName("title")
        layout.addWidget(footer)
        self.timer = QTimer(self); self.timer.timeout.connect(self.poll_updates); self.timer.start(150)

    def poll_updates(self):
        try:
            while True:
                kind, value = updates.get_nowait()
                if kind == "hero":
                    self.hero.setText(value.removeprefix("npc_dota_hero_").replace("_", " ").title())
                    self.hint.setText("Герой получен из Dota 2.\nСледующий этап — позиции, сборки и руководство.")
                elif kind == "connected":
                    self.status.setText("● ПОДКЛЮЧЕНО")
        except Empty:
            pass

if __name__ == "__main__":
    threading.Thread(target=run_server, daemon=True).start()
    qt_app = QApplication(sys.argv)
    window = Overlay(); window.show()
    sys.exit(qt_app.exec())
