import color_sensor
import distance_sensor
import force_sensor
import motor
import color
import runloop
from hub import port

async def serch_color2():
    f=True
    # print("serch")
    red,green,blue,intensity=color_sensor.rgbi(port.F)
    l=[red,green,blue]
    if intensity>300 and intensity<500 and max(l)-min(l)>45:
        # print(intensity)
        print(red,green,blue,intensity)

        return True
    else:
        return False


def stop_end(stop_num):
    # print("A")
    if stop_num == 0:
        # red
        if color_sensor.color(port.F) == color.RED:
            return True

    elif stop_num ==1:
        #green
        if color_sensor.color(port.F) == color.GREEN:
            return True

    elif stop_num ==2:
        #blue
        if color_sensor.color(port.F) == color.BLUE:
            return True

    return False


def rgbi():
    red,green,blue=color_sensor.rgbi(port.F)[0:3]
    if red > green and red > blue:
        return 0
    elif green > red and green > blue:
        return 1
    elif blue > red and blue > green:
        return 2

async def stop_and_back():
    velocity = 300
    degrees = 30

    motor.run_for_degrees(port.A, 0, 0)
    motor.run_for_degrees(port.B, 0, 0)
    await runloop.sleep_ms(4000)
    motor.run_for_degrees(port.A, degrees*27, velocity)
    motor.run_for_degrees(port.B, -degrees*27, velocity)
    await runloop.sleep_ms(4000)#iminai
    motor.run_for_degrees(port.A, degrees+30, velocity)
    motor.run_for_degrees(port.B, -degrees-30, velocity - 400)
    await runloop.sleep_ms(4000) #iminai
    motor.run_for_degrees(port.A, -degrees-100, velocity)
    motor.run_for_degrees(port.B, degrees+100, velocity)
    await runloop.sleep_ms(2000) #iminai


def curve(before_color):
    VELOCITY=200#基準速度
    COLOR_NUM=0.1
    CURVE_NUM=0.7
    DIFF_NUM=10

    now_color=color_sensor.reflection(port.F)
    color_diff=now_color-before_color
    color_now=color_sensor.color(port.F)
    if color_now==color.RED or color_now==color.GREEN or color_now==color.BLUE:
        return -VELOCITY, VELOCITY, now_color
    elif now_color>55:
        return (-VELOCITY+ 150)*CURVE_NUM, (VELOCITY + 150)*CURVE_NUM, now_color
    elif now_color<45 and now_color!=-1:
        return (-VELOCITY -150)*CURVE_NUM, (VELOCITY-150)*CURVE_NUM, now_color
    elif color_diff<DIFF_NUM and color_diff>-DIFF_NUM:
        return -VELOCITY, VELOCITY, now_color

    else:
        return (-VELOCITY + COLOR_NUM*(color_diff-50))*CURVE_NUM, ( VELOCITY + COLOR_NUM*(color_diff-50))*CURVE_NUM, now_color



async def move():
    TIME = 2000#基準時間(この時間進むわけでない)
    color=color_sensor.reflection(port.F)
    stop_flg=False
    stop_num=1
    s_f=False

    while True:
        s_f=await serch_color2()
        if s_f==True and stop_flg==False:
            print(s_f)
            stop_num=rgbi()
            print(stop_num)
            stop_flg=True
            motor.run_for_degrees(port.A, -30*27, 300)
            motor.run_for_degrees(port.B, 30*27, 300)
            await runloop.sleep_ms(4000)
            # #デバック用#
            # motor.stop(port.A)
            # motor.stop(port.B)
            # print(stop_num)
            # await runloop.sleep_ms(3000)
            # #

        if distance_sensor.distance(port.C) <= 40 and distance_sensor.distance(port.C)!=-1:
            await stop_and_back()
        await runloop.sleep_ms(5)#要調整
        velo_l,velo_r,color=curve(color)
        motor.run_for_time(port.A, TIME, int(velo_l))
        motor.run_for_time(port.B, TIME, int(velo_r))
        # print(color_sensor.rgbi(port.F)[3])

        if stop_flg and stop_end(stop_num):
            motor.stop(port.A)
            motor.stop(port.B)
            # まあ、止まるの速いと思うならちょっと進めて
            break
        
        if stop_num==1 and  color_sensor.color(port.F) == 3:
            motor.run_for_degrees(port.A, -150, 300)
            motor.run_for_degrees(port.B, 150, 300)
            break       



async def main():
    while True:
        if force_sensor.force(port.D) > 0 :
            await move()
            break
    print("end")


runloop.run(main())#メインの関数を呼び起こします