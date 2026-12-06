from servo import Servo#importation de la classe Servo depuis le fichier servo.py
from machine import ADC, Pin, I2C#importation des classes ADC, Pin et I2C depuis le module machine
from time import sleep#importation de la fonction sleep depuis le module time
import ssd1306#importation de la classe SSD1306_I2C depuis le fichier ssd1306.py
import stepmotor#importation du module stepmotor.py
from machine import SoftI2C

i2c = SoftI2C(sda=Pin(0), scl=Pin(1), freq=100000)#initialisation de l'objet I2C avec les broches SDA et SCL et une fréquence de 100 kHz
oled = ssd1306.SSD1306_I2C(128, 64, i2c)#initialisation de l'objet SSD1306_I2C avec une résolution de 128x64 pixels

IN1 = 6# initialisation de la broche IN1 pour le moteur pas à pas
IN2 = 7# initialisation de la broche IN2 pour le moteur pas à pas
IN3 = 8# initialisation de la broche IN3 pour le moteur pas à pas
IN4 = 9# initialisation de la broche IN4 pour le moteur pas à pas
stepper_motor = stepmotor.FullStepMotor.frompins(IN1, IN2, IN3, IN4)# initialisation de l'objet FullStepMotor avec les broches IN1, IN2, IN3 et IN4
stepper_motor.reset()# initialisation de la position du moteur pas à pas à 0

joy_y = ADC(26)# initialisation de l'objet ADC pour le joystick sur la broche 26
joy_x = ADC(27)# initialisation de l'objet ADC pour le joystick sur la broche 27
servo = Servo(28)# initialisation de l'objet Servo avec la broche 28

bp_reset = Pin(2, Pin.IN, Pin.PULL_DOWN)# initialisation de la broche 2 pour le bouton reset avec une résistance de tirage vers le bas
bp_home = Pin(3, Pin.IN, Pin.PULL_DOWN)# initialisation de la broche 3 pour le bouton home avec une résistance de tirage vers le bas

while True:
    X = joy_x.read_u16()# lecture de la valeur du joystick sur l'axe X (horizontal) et stockage dans la variable X
    Y = joy_y.read_u16()# lecture de la valeur du joystick sur l'axe Y (vertical) et stockage dans la variable Y

    angle_servo = int((X / 65535) * 180)# conversion de la valeur du joystick sur l'axe X en angle pour le servo-moteur (0 à 180 degrés)
    servo.move(angle_servo)# déplacement du servo-moteur à l'angle calculé

    if bp_reset.value() == 1:# si le bouton reset est pressé
        stepper_motor.reset()# remise à zéro de la position du moteur pas à pas
        sleep(0.25)# pause de 0,25 seconde pour éviter les rebonds du bouton
    elif bp_home.value() == 1:# si le bouton home est pressé
        stepper_motor.step_until(0)# déplacement du moteur pas à pas jusqu'à la position 0 (home)
        sleep(0.25)# pause de 0,25 seconde pour éviter les rebonds du bouton
    else:
        if Y > 39321:# si la valeur du joystick sur l'axe Y est supérieure à 39321
            stepper_motor.step(10)# déplacement du moteur pas à pas de 10 pas dans le sens horaire
        elif Y < 26214:# si la valeur du joystick sur l'axe Y est inférieure à 26214
            stepper_motor.step(-10)# déplacement du moteur pas à pas de 10 pas dans le sens antihoraire
        else:
            sleep(0.05)# pause de 0,05 seconde pour éviter les mouvements brusques du moteur pas à pas

    oled.fill(0)# effacement de l'écran OLED
    oled.text("Etat Moteurs", 0, 0)# affichage du texte "Etat Moteurs" à la position (0, 0) sur l'écran OLED
    oled.text(f"Servo: {angle_servo} deg", 0, 20)# affichage de l'angle du servo-moteur à la position (0, 20) sur l'écran OLED
    oled.text(f"Pas:   {stepper_motor.pos}", 0, 40)# affichage de la position du moteur pas à pas à la position (0, 40) sur l'écran OLED
    oled.show()# affichage de l'écran OLED avec les informations mises à jour