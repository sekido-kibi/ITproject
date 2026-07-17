#コース１

import color_sensor
import device
import distance_sensor
import color_matrix
import force_sensor
from hub import light_matrix
import motor
import color
import runloop
from hub import port


def turn():
    if color_sensor.reflection(port.F)<=45:
        return 2
    elif color_sensor.reflection(port.F)>=55 and color_sensor.reflection(port.F)<=75:
        return 1
    elif color_sensor.reflection(port.F)>=45 and color_sensor.reflection(port.F)<=55:
        return 0
    elif color_sensor.reflection(port.F)>=75:
        # return -1
        return 1

async def check():
    time_s = 200#直進時の基準時間
    time_c = 150#カーブ時の基準時間
    velocity=400#1回転

    while True:
        turn_n=turn()
        if turn_n==0:
            #直進
            motor.run_for_time(port.A, time_s, -velocity)
            motor.run_for_time(port.B, time_s, velocity)
            # await runloop.sleep_ms(time_s-70)    #モータが指定時間進むまで待つ

        elif turn_n==1:
            #右折
            motor.run_for_time(port.A, time_c, -velocity+200)
            motor.run_for_time(port.B,time_c, velocity+200)
            # await runloop.sleep_ms(time_s-70)

        elif turn_n==2:
            #左折
            motor.run_for_time(port.A, time_c, -velocity-200)
            motor.run_for_time(port.B,time_c, velocity-200)
            # await runloop.sleep_ms(time_s-70)

        elif turn_n == -1:
            break
        else:
            pass


async def main():


    # await move()
    print("start")
    await check()
    print("end")







runloop.run(main())#メインの関数を呼び起こします