from servo import Servo
from machine import ADC, Pin, I2C
from time import sleep
from ssd1306 import SSD1306_I2C
import stepmotor
i2c = I2C(0, sda=Pin(20), scl=Pin(21), freq=400000)
oled = SSD1306_I2C(128, 64, i2c)
IN1 = 9
IN2 = 10
IN3 = 11
IN4 = 6
stepper_motor = stepmotor.FullStepper(IN1, IN2, IN3, IN4)
stepper_motor.reset()
joy_x = ADC(26)
joy_y = ADC(27)
servo = Servo(28)
while True:
    
    X = joy_x.read_u16()
    Y = joy_y.read_u16()

    
    angle_servo = int((X / 65535) * 180)
    angle_stepper = int((Y / 65535) * 360)

    # Commande des moteurs
    servo.move(angle_servo)
    stepper_motor.step_until_angle(angle_stepper)

    
    oled.fill(0)  
    oled.text("Etat Moteurs", 0, 0)
    oled.text(f"Servo: {angle_servo} deg", 0, 20)
    oled.text(f"Pas:   {angle_stepper} deg", 0, 40)
    oled.show()   

    sleep(0.1)
                        

