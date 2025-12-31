import sounddevice as sd
import numpy as np
import threading

class AudioManager:
    def __init__(self):
        self.sounds = {}
        self._generate_default_sounds()

    def _generate_default_sounds(self):
        # Generate a simple collision sound (white noise burst)
        collision_sound = (np.random.rand(44100 // 10) * 2 - 1).astype(np.float32)
        self.sounds['collision'] = collision_sound

        # Generate a simple booster sound (rising tone)
        t = np.linspace(0, 0.2, int(0.2 * 44100), False)
        booster_sound = np.sin(440 * 2**t * t) * 0.5
        self.sounds['booster'] = booster_sound.astype(np.float32)

    def play_sound(self, sound_name):
        if sound_name in self.sounds:
            sound_data = self.sounds[sound_name]

            def play():
                sd.play(sound_data, samplerate=44100)
                sd.wait()

            sound_thread = threading.Thread(target=play)
            sound_thread.start()
