
# def drive(speed, angle):
#     global M1, M2, M3, M4
#     M1 = speed * sind(angle - 45)
#     M2 = speed * sind(angle - 135)
#     M3 = speed * sind(angle - 225)
#     M4 = speed * sind(angle - 315)

# def turn(speed):
#     global M1, M2, M3, M4
#     M1 = speed
#     M2 = speed
#     M3 = speed
#     M4 = speed

# def stop():
#     global M1, M2, M3, M4
#     M1 = 0
#     M2 = 0
#     M3 = 0
#     M4 = 0

# SPEED = 75
# TOL = 5
# CENTER_SPEED = 45

# def go_to_center():
#     fb_diff = US_Front - US_Back
#     lr_diff = US_Left - US_Right

#     if abs(fb_diff) <= TOL and abs(lr_diff) <= TOL:
#         stop()
#         return

#     move_angle = atan2d(lr_diff, fb_diff)
#     drive(CENTER_SPEED, move_angle)

# def loop():
#     if not Ball_Seen:
#         go_to_center()
#         return

#     if Goal_Angle > 10:
#         turn(SPEED)
#     elif Goal_Angle < -10:
#         turn(-SPEED)
#     elif Ball_Dist < 12 and abs(Ball_Angle) < 10:
#         Kick = 1.0
#     elif Ball_Dist >= 12 and abs(Ball_Angle) < 10:
#         drive(SPEED, 0)
#     elif Ball_Angle > 10:
#         drive(SPEED, Ball_Angle + 60)
#     elif Ball_Angle < -10:
#         drive(SPEED, Ball_Angle - 60)
#     else:
#         stop()


def drive(speed, angle):
    global M1, M2, M3, M4
    M1 = speed * sind(angle - 45)
    M2 = speed * sind(angle - 135)
    M3 = speed * sind(angle - 225)
    M4 = speed * sind(angle - 315)

def turn(speed):
    global M1, M2, M3, M4
    M1 = speed
    M2 = speed
    M3 = speed
    M4 = speed

def stop():
    global M1, M2, M3, M4
    M1 = 0
    M2 = 0
    M3 = 0
    M4 = 0

SPEED = 75
POS_TOL = 3
CENTER_SPEED = 45

def go_to_center():
    x_err = -PosX
    y_err = -PosY

    if abs(x_err) <= POS_TOL and abs(y_err) <= POS_TOL:
        stop()
        return

    move_angle = atan2d(y_err, x_err)
    drive(CENTER_SPEED, move_angle)

def loop():
    if not Ball_Seen:
        go_to_center()
        return

    if Goal_Angle > 10:
        turn(SPEED)
    elif Goal_Angle < -10:
        turn(-SPEED)
    elif Ball_Dist < 12 and abs(Ball_Angle) < 10:
        Kick = 1.0
    elif Ball_Dist >= 12 and abs(Ball_Angle) < 10:
        drive(SPEED, 0)
    elif Ball_Angle > 10:
        drive(SPEED, Ball_Angle + 60)
    elif Ball_Angle < -10:
        drive(SPEED, Ball_Angle - 60)
    else:
        stop()