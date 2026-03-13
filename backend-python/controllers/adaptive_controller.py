class AdaptiveController:
    def __init__(self):
        self.dyslexia_mode = False
        self.adhd_mode = False

    def toggle_dyslexia_profile(self):
        self.dyslexia_mode = not self.dyslexia_mode
        # In backend, perhaps return the mode or apply logic
        return self.dyslexia_mode

    def toggle_adhd_profile(self):
        self.adhd_mode = not self.adhd_mode
        return self.adhd_mode