#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SPAM-BOT Working - Version that definitely works
"""

import sys
import time
import threading
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, 
                             QCheckBox, QSpinBox, QTextEdit,
                             QMessageBox, QShortcut, QSplashScreen)
from PyQt5.QtCore import QTimer, QThread, pyqtSignal, Qt
from PyQt5.QtGui import QKeySequence, QPixmap, QIcon
import pyautogui
import pyperclip

class SpamThread(QThread):
    """Thread for spam execution"""
    status_update = pyqtSignal(str)
    
    def __init__(self, message, delay, auto_enter, auto_alt_enter, auto_ctrl_enter):
        super().__init__()
        self.message = message
        self.delay = delay
        self.auto_enter = auto_enter
        self.auto_alt_enter = auto_alt_enter
        self.auto_ctrl_enter = auto_ctrl_enter
        self.is_running = False
        
    def run(self):
        self.is_running = True
        self.status_update.emit("Spam started!")
        
        # Give user time to switch to the target window
        time.sleep(3)
        
        count = 0
        while self.is_running:
            try:
                count += 1
                self.status_update.emit(f"Messages sent: {count}")
                
                # USING ONLY PYPERCLIP - IT WORKS WITH ANY TEXT
                pyperclip.copy(self.message)
                pyautogui.hotkey('ctrl', 'v')
                
                # Press the appropriate keys
                if self.auto_ctrl_enter:
                    pyautogui.hotkey('ctrl', 'enter')
                elif self.auto_alt_enter:
                    pyautogui.hotkey('alt', 'enter')
                elif self.auto_enter:
                    pyautogui.press('enter')
                
                # Delay
                time.sleep(self.delay / 1000.0)
                
            except Exception as e:
                self.status_update.emit(f"Error: {str(e)}")
                break
                
    def stop(self):
        self.is_running = False
        self.status_update.emit("Spam stopped")

class SpamBot(QMainWindow):
    def __init__(self):
        super().__init__()
        self.spam_thread = None
        self.is_spamming = False
        self.init_ui()
        self.setup_shortcuts()
        
    def init_ui(self):
        """Initialize graphical interface"""
        self.setWindowTitle("SPAM-BOT WORKING")
        self.setGeometry(300, 300, 500, 450)
        self.setFixedSize(500, 450)
        
        # Set window icon
        try:
            icon = QPixmap("{FD020A7D-445C-4542-BB6A-A9450BE118BA}.png")
            if not icon.isNull():
                # Scale icon to appropriate size (32x32 is standard for window icons)
                icon = icon.scaled(32, 32, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.setWindowIcon(QIcon(icon))
        except Exception as e:
            print(f"Failed to load window icon: {e}")
        
        # Set black-white-purple style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #000000;
                color: #ffffff;
            }
            QWidget {
                background-color: #000000;
                color: #ffffff;
            }
        """)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Title
        title_label = QLabel("SPAM-BOT WORKING")
        title_label.setStyleSheet("""
            font-size: 24px; 
            font-weight: bold; 
            color: #ffffff; 
            text-align: center;
            background-color: #000000;
            border: 2px solid #8A2BE2;
            padding: 10px;
            margin: 10px;
        """)
        title_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title_label)
        
        # Message input field
        self.message_input = QTextEdit()
        self.message_input.setPlaceholderText("Enter ANY text for spam...")
        self.message_input.setMaximumHeight(80)
        self.message_input.setStyleSheet("""
            QTextEdit {
                background-color: #ffffff;
                color: #000000;
                border: 2px solid #8A2BE2;
                font-size: 14px;
                padding: 5px;
            }
        """)
        main_layout.addWidget(self.message_input)
        
        # Checkboxes for keys
        self.auto_enter_cb = QCheckBox("Enter")
        self.auto_alt_enter_cb = QCheckBox("Alt+Enter")
        self.auto_ctrl_enter_cb = QCheckBox("Ctrl+Enter")
        self.auto_enter_cb.setChecked(True)
        
        # Style the checkboxes
        checkbox_style = """
            QCheckBox {
                color: #8A2BE2;
                font-size: 14px;
                font-weight: bold;
            }
            QCheckBox::indicator {
                width: 20px;
                height: 20px;
                border: 2px solid #8A2BE2;
                background-color: #000000;
            }
            QCheckBox::indicator:checked {
                background-color: #8A2BE2;
            }
        """
        self.auto_enter_cb.setStyleSheet(checkbox_style)
        self.auto_alt_enter_cb.setStyleSheet(checkbox_style)
        self.auto_ctrl_enter_cb.setStyleSheet(checkbox_style)
        
        keys_layout = QHBoxLayout()
        keys_layout.addWidget(self.auto_enter_cb)
        keys_layout.addWidget(self.auto_alt_enter_cb)
        keys_layout.addWidget(self.auto_ctrl_enter_cb)
        keys_layout.addStretch()
        main_layout.addLayout(keys_layout)
        
        # Delay
        delay_layout = QHBoxLayout()
        delay_label = QLabel("Delay (ms):")
        delay_label.setStyleSheet("color: #8A2BE2; font-size: 14px; font-weight: bold;")
        delay_layout.addWidget(delay_label)
        
        self.delay_spinbox = QSpinBox()
        self.delay_spinbox.setRange(100, 5000)
        self.delay_spinbox.setValue(1000)
        self.delay_spinbox.setStyleSheet("""
            QSpinBox {
                background-color: #ffffff;
                color: #000000;
                border: 2px solid #8A2BE2;
                font-size: 14px;
                padding: 5px;
            }
        """)
        delay_layout.addWidget(self.delay_spinbox)
        delay_layout.addStretch()
        main_layout.addLayout(delay_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.start_button = QPushButton("START")
        self.start_button.setStyleSheet("""
            QPushButton {
                background-color: #8A2BE2;
                color: #ffffff;
                border: 2px solid #8A2BE2;
                padding: 15px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #9932CC;
            }
            QPushButton:pressed {
                background-color: #7B68EE;
            }
        """)
        self.start_button.clicked.connect(self.toggle_spam)
        
        self.stop_button = QPushButton("STOP")
        self.stop_button.setStyleSheet("""
            QPushButton {
                background-color: #000000;
                color: #ffffff;
                border: 2px solid #8A2BE2;
                padding: 15px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #333333;
            }
            QPushButton:pressed {
                background-color: #666666;
            }
        """)
        self.stop_button.clicked.connect(self.stop_spam)
        self.stop_button.setEnabled(False)
        
        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.stop_button)
        main_layout.addLayout(button_layout)
        
        # Status
        self.status_label = QLabel("Ready to work")
        self.status_label.setStyleSheet("color: #ffffff; font-size: 14px; font-style: italic;")
        self.status_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.status_label)
        
        # Instructions
        instructions = QLabel("""
        <b>SIMPLE INSTRUCTIONS:</b><br>
        1. Enter ANY text (English, Ukrainian, numbers, symbols)<br>
        2. Choose a key (Enter, Alt+Enter, Ctrl+Enter)<br>
        3. Set the delay<br>
        4. Press START <br>
        5. Switch to the target window within 3 seconds<br>
        <b>THIS VERSION USES ONLY PYPERCLIP - IT WORKS WITH ANY TEXT!</b>
        """)
        instructions.setStyleSheet("""
            color: #ffffff; 
            background-color: #000000; 
            border: 1px solid #8A2BE2; 
            padding: 10px; 
            font-size: 12px;
        """)
        instructions.setWordWrap(True)
        main_layout.addWidget(instructions)
        
    def setup_shortcuts(self):
        """Setup hotkeys"""
        self.f6_shortcut = QShortcut(QKeySequence("F6"), self)
        self.f6_shortcut.activated.connect(self.toggle_spam)
        
    def toggle_spam(self):
        """Toggle spam"""
        print(f"toggle_spam called, is_spamming = {self.is_spamming}")
        if not self.is_spamming:
            self.start_spam()
        else:
            self.stop_spam()
            
    def start_spam(self):
        """Start spam"""
        print("start_spam called")
        message = self.message_input.toPlainText().strip()
        print(f"Message: '{message}'")
        
        if not message:
            print("Error: no text")
            QMessageBox.warning(self, "Error", "Enter text!")
            return
            
        if not (self.auto_enter_cb.isChecked() or 
                self.auto_alt_enter_cb.isChecked() or 
                self.auto_ctrl_enter_cb.isChecked()):
            print("Error: no key selected")
            QMessageBox.warning(self, "Error", "Choose a key!")
            return
            
        # Create spam thread
        self.spam_thread = SpamThread(
            message,
            self.delay_spinbox.value(),
            self.auto_enter_cb.isChecked(),
            self.auto_alt_enter_cb.isChecked(),
            self.auto_ctrl_enter_cb.isChecked()
        )
        
        self.spam_thread.status_update.connect(self.update_status)
        self.spam_thread.start()
        
        self.is_spamming = True
        self.start_button.setText("PAUSE")
        self.start_button.setStyleSheet("""
            QPushButton {
                background-color: #8A2BE2;
                color: #ffffff;
                border: 2px solid #8A2BE2;
                padding: 15px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #9932CC;
            }
        """)
        self.stop_button.setEnabled(True)
        
        
    def stop_spam(self):
        """Stop spam"""
        if self.spam_thread and self.spam_thread.isRunning():
            self.spam_thread.stop()
            self.spam_thread.wait()
            
        self.is_spamming = False
        self.start_button.setText("START")
        self.start_button.setStyleSheet("""
            QPushButton {
                background-color: #8A2BE2;
                color: #ffffff;
                border: 2px solid #8A2BE2;
                padding: 15px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #9932CC;
            }
            QPushButton:pressed {
                background-color: #7B68EE;
            }
        """)
        self.stop_button.setEnabled(False)
        self.status_label.setText("Spam stopped")
        
    def update_status(self, message):
        """Update status"""
        self.status_label.setText(message)
        
    def closeEvent(self, event):
        """Handle program closing"""
        if self.is_spamming:
            self.stop_spam()
        event.accept()

def main():
    app = QApplication(sys.argv)
    
    # PyAutoGUI settings
    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 0.1
    
    # Create splash screen with image
    try:
        pixmap = QPixmap("Black and Purple Digital Glitch Tech YouTube Thumbnail.png")
        if not pixmap.isNull():
            # Scale the image
            pixmap = pixmap.scaled(600, 400, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            splash = QSplashScreen(pixmap)
            splash.show()
            app.processEvents()
            
            # Show splash screen for 3 seconds
            time.sleep(3)
            splash.close()
    except Exception as e:
        print(f"Failed to load image: {e}")
    
    window = SpamBot()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
