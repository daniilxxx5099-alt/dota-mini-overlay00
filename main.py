import sys
import threading
from flask import Flask, request, jsonify
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout

app = Flask(__name__)
state = {"hero": "Ожидание Dota 2…", "status": "Нет данных от игры"}

@app.route("/", methods=["GET", "POST"])
def gsi():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        hero = data.get("hero", {})
        name = hero.get("name") or hero.get("localized_name") or "Герой не выбран"
        state["hero"] = str(name).replace("npc_dota_hero_", "")
        state["status"] = "Получены данные от Dota 2"
        return jsonify({"ok": True})
    return jsonify(state)

def run_server():
    app.run(host="127.0.0.1", port=53000, debug=False, use_reloader=False)

class Overlay(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dota 2 Mini Overlay")
        self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground, False)
        self.setStyleSheet("QWidget { background: #171923; color: white; border: 1px solid #596273; border-radius: 8px; } QLabel { border: 0; padding: 3px; }")
        self.hero = QLabel(state["hero"])
        self.status = QLabel(state["status"])
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("DOTA 2 MINI OVERLAY"))
        layout.addWidget(self.hero)
        layout.addWidget(self.status)
        self.resize(270, 105)
        self.move(30, 100)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh)
        self.timer.start(500)

    def refresh(self):
        self.hero.setText("Герой: " + state["hero"])
        self.status.setText(state["status"])

if __name__ == "__main__":
    threading.Thread(target=run_server, daemon=True).start()
    qt = QApplication(sys.argv)
    window = Overlay()
    window.show()
    sys.exit(qt.exec())
