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

Y_MAX = 40
SPEED = 75

def loop():
    my_owngoal_dist = abs(OwnGoal_Dist * cosd(OwnGoal_Angle))
    print(my_owngoal_dist)
    if PosY > Y_MAX and Ball_Angle > 0 and my_owngoal_dist > 10 and Ball_Dist < 50:
        drive(SPEED, 180)
    elif PosY < -Y_MAX and Ball_Angle < 0 and my_owngoal_dist > 10  and Ball_Dist < 50:
        drive(SPEED, 180)
    elif Ball_Caught:
        Kick = 1.0
    elif my_owngoal_dist < 20:
        drive(SPEED, 0)
    elif my_owngoal_dist > 30:
        drive(SPEED, 180)
    elif PosY > Y_MAX:
        drive(SPEED, -90)
    elif PosY < -Y_MAX:
        drive(SPEED, 90)
    elif Ball_Angle > 0:
        drive(SPEED, 90)
    elif Ball_Angle < 0:
        drive(SPEED, -90)