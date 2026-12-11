# Yunze Wu | Applied AI and Robotics

I study applied artificial intelligence and robotics at Houston Community College. I am interested in how someone can check the conclusions a vision system draws from an image or video.

## ITAI 1378 | Computer Vision

These projects explore image processing, object detection and evaluation using Python, PyTorch, TorchVision, Ultralytics, OpenCV and Google Colab.

### [Shelf Bottle Counter](https://colab.research.google.com/drive/1n4hu_1aOQORXG4pax1O_S3JL8crNpV0M)

The detector counted 24 bottles across 24 annotated photographs. The reference total was 25, yet the detector got only nine photographs exactly right. Its mean absolute error was 0.79 bottles per photograph. A rule that always predicts one bottle got 23 photographs right because 23 contained a single labeled bottle. A close total can hide mistakes at individual shelf positions.

### Video monitoring and repeated alerts

The system detects objects in video frames and uses detection confidence, position and the time since the previous alert to decide when to notify the viewer. On the same footage, the basic rule generated 57 alerts. Adding a cooldown reduced that to four. This shows how remembering a recent alert can reduce repeated notifications. Determining whether the system missed an event requires checking the alerts against the footage.

GitHub: [YuznW](https://github.com/YuznW)  
Contact: W216958427@student.hccs.edu
