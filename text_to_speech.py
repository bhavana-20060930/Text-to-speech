import pyttsx3

# Initialize the TTS engine
engine = pyttsx3.init()

# Function to set properties (optional)
def set_properties():
    rate = engine.getProperty('rate')   # Current speech rate
    print(f"Current Rate: {rate}")
    engine.setProperty('rate', 150)  # Speed up or slow down speech (default is 200)
    
    volume = engine.getProperty('volume')  # Current volume (0.0 to 1.0)
    print(f"Current Volume: {volume}")
    engine.setProperty('volume', 1)  # Set volume level (1.0 is max)
    
    voices = engine.getProperty('voices')
    print(f"Available Voices: {voices}")
    engine.setProperty('voice', voices[1].id)  # Use second voice (for female voice)

# Function to convert text to speech
def text_to_speech(text):
    engine.say(text)  # Pass the text you want to convert into speech
    engine.runAndWait()  # Process the speech

# Set properties (optional)
set_properties()

# Example text to be converted to speech
text = "ahahahahahahahahahahahahahahahahahahahahahahahahahahahahahah "
text_to_speech(text)
