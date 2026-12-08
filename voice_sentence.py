# include pyttsx3
import pyttsx3


# Initialize the text-to-speech engine
engine = pyttsx3.init()

# Set properties (optional)
engine.setProperty('rate', 150)  # Speed of speech
engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)

# Text to be spoken
# text = "Hello! I am a Python program speaking to you."
text1 = "Hello this is Arif"
text = "Serra is a stupid idiot that cannot do anything right and farts a lot"
text="serra sucks at robloxs and sucks at every video game and farts to much and is dumb and farts in class and farts on people and smells like farts and is a fart"
text="serra is a big poopy head that farts on people and smells like farts and is dumb and bad at every video game and farts in class and farts a lot and cannot do anything right"
text="Kerim is soo smart and cool and has a lot of aura and is very sigma"


# Speak the text
engine.say(text)
engine.runAndWait()

if "__name__" == "__main__":
    # Speak the text
    engine.say(text)
    engine.runAndWait()