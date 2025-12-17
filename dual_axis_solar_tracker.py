
import Arduino, util
import time

board = Arduino('COM3')

it = util.Iterator(board)
it.start()

ldr_TL = board.get_pin('a:0:i')  # Top Left
ldr_TR = board.get_pin('a:1:i')  # Top Right
ldr_BL = board.get_pin('a:2:i')  # Bottom Left
ldr_BR = board.get_pin('a:3:i')  # Bottom Right

servo_horizontal = board.get_pin('d:9:s')   # Horizontal axis
servo_vertical   = board.get_pin('d:10:s')  # Vertical axis

horizontal_angle = 90
vertical_angle = 90

servo_horizontal.write(horizontal_angle)
servo_vertical.write(vertical_angle)

tolerance = 0.05

time.sleep(2)
print("Dual Axis Solar Tracker Started")

while True:
    TL = ldr_TL.read()
    TR = ldr_TR.read()
    BL = ldr_BL.read()
    BR = ldr_BR.read()

    if None in (TL, TR, BL, BR):
        continue

    top_avg = (TL + TR) / 2
    bottom_avg = (BL + BR) / 2
    left_avg = (TL + BL) / 2
    right_avg = (TR + BR) / 2

    if top_avg > bottom_avg + tolerance:
        vertical_angle -= 1
    elif bottom_avg > top_avg + tolerance:
        vertical_angle += 1

    if left_avg > right_avg + tolerance:
        horizontal_angle += 1
    elif right_avg > left_avg + tolerance:
        horizontal_angle -= 1

    horizontal_angle = max(0, min(180, horizontal_angle))
    vertical_angle = max(0, min(180, vertical_angle))

    servo_horizontal.write(horizontal_angle)
    servo_vertical.write(vertical_angle)

    print(f"H:{horizontal_angle} V:{vertical_angle} | "
          f"LDRs: {TL:.2f}, {TR:.2f}, {BL:.2f}, {BR:.2f}")

    time.sleep(0.1)
