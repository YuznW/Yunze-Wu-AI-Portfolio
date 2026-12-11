# MarkerGuard | PiDog marker approach simulator

Yunze Wu · ITAI 2374

The program checks a synthetic camera frame for a red target, uses its horizontal position to choose a steering response and checks simulated range input before approaching. Run `python -m pip install numpy` followed by `python marker_guard.py` in Python 3.10 or later. Inputs are generated locally; no camera or robot is required.

The test covers 13 replay steps, eight range faults and four vision checks. Its assertions cover the controller's decisions on these inputs. Motor response, camera noise, range calibration and physical stopping distance still require testing on a PiDog.
