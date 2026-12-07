def drive(speed, angle):
    M1 = speed * sind(angle - 45)
    M2 = speed * sind(angle - 135)
    M3 = speed * sind(angle - 225)
    M4 = speed * sind(angle - 315)

def turn(speed):
    M1 = speed
    M2 = speed
    M3 = speed
    M4 = speed
    
def stop():
    M1 = 0
    M2 = 0
    M3 = 0
    M4 = 0
    
SPEED = 75
    
def loop():
    if Goal_Angle > 10:
        turn(SPEED)
    elif Goal_Angle < -10:
        turn(-SPEED)
    elif Ball_Dist < 12 and abs(Ball_Angle) < 10: # elif: Ball_Caught:
        Kick = 1.0
    elif Ball_Dist >= 12 and abs(Ball_Angle) < 10:
        drive(SPEED, 0)
    elif Ball_Seen and Ball_Angle > 10:
        drive(SPEED, Ball_Angle + 60)
    elif Ball_Seen and Ball_Angle < -10:
        drive(SPEED, Ball_Angle - 60)









                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            