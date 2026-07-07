from machine import Pin
import time

# LED externo conectado ao pino 12
led = Pin(12, Pin.OUT)

while True:
    led.value(1)  # Liga o LED
    time.sleep(1)
    led.value(0)  # Desliga o LED
    time.sleep(1)
