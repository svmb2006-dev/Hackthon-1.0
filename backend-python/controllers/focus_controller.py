import threading
import time

class FocusController:
    def __init__(self):
        self.timer = None
        self.inactivity_threshold = 30  # seconds

    def start_timer(self):
        if self.timer:
            self.timer.cancel()
        self.timer = threading.Timer(self.inactivity_threshold, self.check_inactivity)
        self.timer.start()

    def stop_timer(self):
        if self.timer:
            self.timer.cancel()
            self.timer = None

    def check_inactivity(self):
        # Placeholder: in real app, check user activity
        print("Checking for inactivity...")
        self.trigger_nudge()

    def trigger_nudge(self):
        print("Nudge: Need help? Try simplifying the text.")