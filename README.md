# 🐢 TurtleSim ROS2 - Custom Motion Control

This project demonstrates how to control multiple turtles in the `turtlesim` simulator using ROS2 `(rclpy)`.
The turtles execute different movement patterns, including a square path and a circular path.


---

## 🎯 Objective  

Manipulate the turtlesim package in ROS 2 by executing various commands and actions:

- Launch the turtle simulator

- Move the turtle manually

- Spawn a second turtle

-Control both turtles with custom Python scripts


---

## ✅ Requirements

- ROS 2 Humble installed
- Python 3
- `turtlesim` package (default in ROS 2 Desktop)

---
## 🔧 Steps and Commands with Explanation

### 1. Install turtlesim package  
```bash
sudo apt update
sudo apt install ros-humble-turtlesim -y
```
Install the official turtlesim package for ROS2.

---

### 2. Run the main turtlesim node

```bash
ros2 run turtlesim turtlesim_node
```
Launches the turtlesim window with the turtle ready to draw.

---

### 3. (Optional) Control the turtle manually using keyboard
```bash
ros2 run turtlesim turtle_teleop_key
```
Allows controlling the turtle using arrow keys.

Note: This may cause freezing inside some virtual machines (see Challenges & Solutions below).



---
### 4. (Optional) Change the background color
```bash

ros2 param set /turtlesim background_r 255
ros2 param set /turtlesim background_g 192
ros2 param set /turtlesim background_b 203
ros2 service call /clear std_srvs/srv/Empty

```
Change the RGB color values of the background, then clear the screen to apply.

---
### 5. Spawn a second turtle
```bash
ros2 service call /spawn turtlesim/srv/Spawn "{x: 5.0, y: 3.0, theta: 0.0}"
```
Creates a new turtle (named turtle2) at the specified coordinates.

---

### 6. Run the Python script
```bash
python3 move_turtles.py
```

- Basic movement (forward/rotate) – uncomment the relevant section in main()

- Square & circle paths – keep the default active

---
# 🐛 Challenges and Solutions


During the implementation, I encountered system freezing when trying to use `turtle_teleop_key` inside the **VMware** virtual machine.
The freezing was caused by **keyboard input handling conflicts** in the VM environment.

- Solution:
I created a **Python automation script** that moves the turtles programmatically (square pattern for Turtle 1, circle for Turtle 2).
This avoids the freezing issue and provides smooth, reproducible control.


---
# 📸 Result

All movements below were implemented and recorded:
#### 1.Basic Movement
![Screenshot](Screenshot_1.png)

---
#### 2.Manual control using arrow keys (`turtle_teleop_key`)  
![Screenshot](Screenshot_2.png)

---
#### 3.Automated movements: square and circle paths  
![Screenshot](Screenshot_3.png)

---
# ✅ Notes
- The project was developed and tested on Ubuntu with ROS 2 Humble inside VMware Player.

- Using the Python automation script prevents system freezing that occurs with manual teleop in some virtualized environments.

---
# References

- [ROS 2 Turtlesim Official Tutorial](https://docs.ros.org/en/humble/Tutorials/Beginner-CLI-Tools/Introducing-Turtlesim/Introducing-Turtlesim.html)
- [ROS 2 Documentation](https://docs.ros.org/en/humble/)

