"""PiDog red marker approach simulator. Simulation only, no GPIO.
Run with Python 3.10+ and NumPy: python marker_guard.py
Coordinates increase to the right. Distances are simulated centimeters.
"""
import numpy as np


def target(frame):
    """Return normalized horizontal error for the dominant red marker."""
    if not isinstance(frame, np.ndarray) or frame.ndim != 3 or frame.shape[2] != 3:
        return None
    if frame.dtype != np.uint8 or min(frame.shape[:2]) < 8:
        return None
    r, g, b = frame.transpose(2, 0, 1)
    y, x = np.where((r > 170) & (g < 90) & (b < 90))
    if len(x) < 20 or np.ptp(x) > frame.shape[1] * .45:
        return None
    return 2 * x.mean() / (frame.shape[1] - 1) - 1


class Guard:
    """Require two clear readings before releasing a stop."""
    def __init__(self):
        self.reset()

    def reset(self):
        self.clear = 0
        return 'STOP'

    def step(self, frame, cm, touch=False):
        if touch or type(cm) not in (int, float) or not 0 < cm <= 400:
            return self.reset()
        error = target(frame)
        if cm <= 25 or error is None:
            return self.reset()
        if self.clear < 2:
            self.clear = self.clear + 1 if cm >= 35 else 0
            if self.clear < 2:
                return 'STOP'
        if abs(error) <= .12:
            return 'FORWARD'
        return 'RIGHT' if error > 0 else 'LEFT'


def image(x):
    frame = np.zeros((60, 101, 3), dtype=np.uint8)
    if x is not None:
        frame[20:30, x-3:x+4, 0] = 255
    return frame


def run():
    guard = Guard()
    # Expected actions are independent test oracles for an ordered replay.
    replay = [
        (20, 60, False, 'STOP'), (20, 60, False, 'LEFT'),
        (80, 50, False, 'RIGHT'), (50, 40, False, 'FORWARD'),
        (50, 30, False, 'FORWARD'), (50, 25, False, 'STOP'),
        (50, 34, False, 'STOP'), (50, 35, False, 'STOP'),
        (50, 35, False, 'FORWARD'), (50, 60, True, 'STOP'),
        (50, 60, False, 'STOP'), (50, 60, False, 'FORWARD'),
        (None, 60, False, 'STOP')]
    for i, (x, cm, touch, expected) in enumerate(replay, 1):
        action = guard.step(image(x), cm, touch)
        print(i, x, cm, touch, action)
        assert action == expected, (i, action, expected)
    faults = [None, -1, 0, float('nan'), float('inf'), 401, '50', True]
    for bad in faults:
        guard.step(image(50), 50)
        assert guard.step(image(50), 50) == 'FORWARD'
        assert guard.step(image(50), bad) == 'STOP'
    noise = image(None)
    noise[0, 0, 0] = 255
    for frame in (None, noise, image(10) + image(90), image(50)[:, :, 0]):
        assert target(frame) is None
    print('PASS: 13 replay steps, 8 range faults, 4 vision checks')


if __name__ == '__main__':
    run()
