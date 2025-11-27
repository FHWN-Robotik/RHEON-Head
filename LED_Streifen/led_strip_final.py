# IMPORTANT: for using this program on the Raspberry Pi, the library rpi_ws281x needs to be installed on the board. Also, the time- and random-modul
#  need to get imported into the program.
#------------------------------------------------------------------------------------------------------------------------------------------
import time
import random
from rpi_ws281x import PixelStrip, Color
#------------------------------------------------------------------------------------------------------------------------------------------

class Strip:

    #----------------------------------------------------------------

    def __init__(self,led_amount,led_pin,led_frequency,led_dma,led_brightness,led_invert):
        self.led_amount = led_amount
        self.led_pin = led_pin
        self.led_frequency = led_frequency
        self.led_dma = led_dma
        self.led_brightness = led_brightness # value between 0 and 255
        self.led_invert = led_invert #RGB -> BGR

        self.strip = PixelStrip(self.led_amount,self.led_pin,self.led_frequency,self.led_dma,self.led_invert,self.led_brightness)
        self.strip.begin()

    #----------------------------------------------------------------

    def steady_color(self,color,wait_for_next_ms,wait_end_ms):
        """strip will shine in one color; color (Color(x,x,x), wait_for_next_ms (waiting until next led will start shining) and wait_end_ms needs to be defined"""
        for i in range(self.led_amount):
            self.strip.setPixelColor(i,color)
            time.sleep(wait_for_next_ms/1000) 
            self.strip.show()
        time.sleep(wait_end_ms/1000)

     #----------------------------------------------------------------   

    def blinking_in_2colors(self, color1, color2, wait_for_next_ms, wait_end_ms):
        #now blinking?
        """if put into an loop, strip will blink in two colors at the same time; both colors (Color(x,x,x),
          wait_for_next_ms (waiting until next led will start shining) and wait_end_ms needs to be defined"""
         
        
        for i in range(self.led_amount): # putting all LEDs out

            self.strip.setPixelColor(i,Color(0,0,0))

        self.strip.show()

        for i in range(self.led_amount): # setting the 2 colors
            if i % 2 == 0:
                self.strip.setPixelColor(i, color1)
            else:
                self.strip.setPixelColor(i,color2)

            time.sleep(wait_for_next_ms/1000)
            self.strip.show()

        time.sleep(wait_end_ms/1000)

    #----------------------------------------------------------------   

    def wheel(self, pos):
        """calculates the color for the rainbow; pos (describes the  current color) need to be defined"""
        if pos < 85: # gradient from green to red
            return Color(pos * 3, 255 - pos * 3, 0)
        
        elif pos < 170: # gradient from red to blue
            pos -= 85
            return Color(255 - pos * 3, 0, pos * 3)
        
        else: # gradient from blue to green
            pos -= 170
            return Color(0, pos * 3, 255 - pos * 3)

    def rainbow(self, wait_ms, iterations):
        """strip will have a rainbow effect, wait_ms (for speed of rainbow) and the amount of iterations need to be pre-defined"""
        for j in range(256 * iterations): # one wheel has 256 steps
            for i in range(self.led_amount):
                self.strip.setPixelColor(i, self.wheel((i + j) & 255)) # i+j for moving rainbow
            self.strip.show()
            time.sleep(wait_ms / 1000.0)

    #----------------------------------------------------------------

    def fadeToBlack(self, pixel, fade_value):
        """calculates the colors for the methode meteroRain; define pixel (=led_position where the meteor starts)
          and fade_value(to what perecentage fade the light in percent)"""
        #caution: fade_value is a perecentage -> value between 0 and 1
        # working if wrong fade_value?
        color = self.strip.getPixelColor(pixel)
        hex_color = f"{color:06x}"  # example: 'ff8000'
        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)

        try:
            r = int(r * fade_value)
            g = int(g * fade_value)
            b = int(b * fade_value)
        
        except OverflowError:
            print("Is the paramteter fade_value (percentage!) a number between 0 and 1?")

        self.strip.setPixelColor(pixel, Color(r, g, b))

    def meteorRain(self, color, meteor_size, meteor_decay, speed_delay, iterations, random_decay=True):
        """a meteor will run once over the led strip; define color (Color(x,x,x)), the meteor_size, meteor_decay (to what percentage fade the leds), 
        speed_delay(how fast is the effect is) and amount of iterations (how long the effect lasts)"""
        # caution: meteor_decay need ta have a value between 0 and 1!
        for j in range(self.led_amount * iterations):
            for i in range(self.led_amount):
                if not random_decay or random.random() > 0.5: #chance of 50% that meteor will fade -> more natural behaviour
                    try:  
                        self.fadeToBlack(i, meteor_decay)
                    except OverflowError:
                        print("Is the paramteter metero_decay (percentage!) a number between 0 and 1?")

            for i in range(meteor_size): #real effect
                if (j - i < self.led_amount) and (j - i >= 0):
                    self.strip.setPixelColor(j - i, color)

            self.strip.show()
            time.sleep(speed_delay / 1000.0)

 #------------------------------------------------------------------------------------------------------------------------------------------       
 # color definitions:
black_color = Color(0,0,0)
blue_color = Color(0,0,255)
green_color = Color(0,255,0)
orange_color = Color(255,165,0)
pink_color = Color(217,2,125)
red_color = Color(255,0,0)
violet_color = Color(238,130,238)
white_color = Color(255,255,255)
yellow_color = Color(255,255,0)


def main():
    strip1 = Strip(30,18,800000,10,255,False)
    strip1.steady_color(black_color,10)
    strip1.meteorRain(red_color, 2, 100, 100,10,True)

if __name__ == "__main__":
    main()

