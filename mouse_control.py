import pyautogui

SCREEN_W,SCREEN_H=pyautogui.size()

SPEED=0.7
SMOOTHING=0.35
SCROLL_SPEED=50

last_x=None
last_y=None

def set_speed(value):
    global SPEED
    SPEED=float(value)

def set_scroll_speed(value):
    global SCROLL_SPEED
    SCROLL_SPEED=int(value)

def move_cursor(x,y):
    global last_x,last_y

    target_x=x*SCREEN_W
    target_y=y*SCREEN_H

    if last_x is None or last_y is None:
        last_x,last_y=pyautogui.position()

    last_x+=(target_x-last_x)*SMOOTHING*SPEED
    last_y+=(target_y-last_y)*SMOOTHING*SPEED

    last_x=max(0,min(SCREEN_W-1,last_x))
    last_y=max(0,min(SCREEN_H-1,last_y))

    pyautogui.moveTo(
        int(last_x),
        int(last_y),
        duration=0
    )

def click():
    pyautogui.click()

def scroll(amount):
    pyautogui.scroll(
        amount*SCROLL_SPEED
    )