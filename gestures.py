import math

def distance(a,b):
    return math.sqrt((a.x-b.x)**2+(a.y-b.y)**2+(a.z-b.z)**2)

def finger_up(hand,tip,pip):
    wrist=hand[0]
    return distance(hand[tip],wrist)>distance(hand[pip],wrist)*1.08

def thumb_direction(hand):
    if hand[4].y<hand[3].y and hand[4].y<hand[2].y:
        return "THUMBS_UP"
    if hand[4].y>hand[3].y and hand[4].y>hand[2].y:
        return "THUMBS_DOWN"
    return "NONE"

def detect_gesture(hand):
    if hand is None:
        return "NONE"

    index=finger_up(hand,8,6)
    middle=finger_up(hand,12,10)
    ring=finger_up(hand,16,14)
    pinky=finger_up(hand,20,18)

    pinch=distance(hand[4],hand[8])

    if pinch<0.06:
        return "PINCH"

    thumb=thumb_direction(hand)

    if thumb=="THUMBS_UP" and not index and not middle and not ring and not pinky:
        return "THUMBS_UP"

    if thumb=="THUMBS_DOWN" and not index and not middle and not ring and not pinky:
        return "THUMBS_DOWN"

    if index and not middle and not ring and not pinky:
        return "POINT"

    if index and middle and not ring and not pinky:
        return "PEACE"

    if index and middle and ring and pinky:
        return "OPEN_PALM"

    if not index and not middle and not ring and not pinky:
        return "FIST"

    return "NONE"