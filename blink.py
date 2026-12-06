from servo import Servo#importation de la classe Servo depuis le fichier servo.py
from machine import ADC, Pin, I2C#importation des classes ADC, Pin et I2C depuis le module machine
from time import sleep#importation de la fonction sleep depuis le module time
from ssd1306 import SSD1306_I2C#importation de la classe SSD1306_I2C depuis le fichier ssd1306.py
import stepmotor#importation du module stepmotor.py

i2c = I2C(0, sda=Pin(20), scl=Pin(21), freq=400000)#initialisation de l'objet I2C avec les broches SDA et SCL et une fréquence de 400 kHz
oled = SSD1306_I2C(128, 64, i2c)#initialisation de l'objet SSD1306_I2C avec une largeur de 128 pixels, une hauteur de 64 pixels et l'objet I2C précédemment créé

IN1 = 9#broche GPIO pour le moteur pas à pas
IN2 = 10#broche GPIO pour le moteur pas à pas
IN3 = 11#broche GPIO pour le moteur pas à pas
IN4 = 6#broche GPIO pour le moteur pas à pas
stepper_motor = stepmotor.FullStepMotor.frompins(IN1, IN2, IN3, IN4)#initialisation de l'objet FullStepMotor avec les broches GPIO pour le moteur pas à pas
stepper_motor.reset()# remise à zéro de la position du moteur pas à pas

joy_x = ADC(26)#broche ADC pour le joystick
joy_y = ADC(27)#broche ADC pour le joystick
servo = Servo(28)#broche GPIO pour le servo

bp_reset = Pin(16, Pin.IN, Pin.PULL_UP)#broche GPIO pour le bouton reset
bp_home = Pin(17, Pin.IN, Pin.PULL_UP)#broche GPIO pour le bouton home

while True:# boucle infinie
    X = joy_x.read_u16()#lecture de la valeur du joystick sur l'axe X
    Y = joy_y.read_u16()#lecture de la valeur du joystick sur l'axe Y   

    angle_servo = int((X / 65535) * 180)#conversion de la valeur du joystick sur l'axe X en angle pour le servo (0 à 180 degrés)
    servo.move(angle_servo)#le servo se déplace à l'angle calculé

    if bp_reset.value() == 0:#si le bouton reset est appuyé
        stepper_motor.reset()# remise à zéro de la position du moteur pas à pas
        sleep(0.25)#attente de 0,25 secondes pour éviter les rebonds du bouton
    elif bp_home.value() == 0:#si le bouton home est appuyé
        stepper_motor.step_until(0)# le moteur pas à pas se déplace jusqu'à la position 0
        sleep(0.25)#attente de 0,25 secondes pour éviter les rebonds du bouton
    else:
        if Y > 39321:#si la valeur du joystick sur l'axe Y est supérieure à 39321
            stepper_motor.step(10)#le moteur pas à pas se déplace de 10 pas
        elif Y < 26214:#si la valeur du joystick sur l'axe Y est inférieure à 26214
            stepper_motor.step(-10)#le moteur pas à pas se déplace de -10 pas
        else:
            sleep(0.05)#attente de 0,05 secondes pour éviter les mouvements brusques du moteur pas à pas

    oled.fill(0)#effacement de l'écran OLED
    oled.text("Etat Moteurs", 0, 0)#affichage du texte "Etat Moteurs" à la position (0, 0) sur l'écran OLED
    oled.text(f"Servo: {angle_servo} deg", 0, 20)#affichage de la position du servo
    oled.text(f"Pas:   {stepper_motor.pos}", 0, 40)#affichage de la position du moteur pas à pas
    oled.show()#affichage de l'écran OLED avec les informations mises à jour