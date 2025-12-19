# File: EnigmaModel.py

""" This is the starter file for the Enigma project. """

from EnigmaView import KEY_DOWN_COLOR, EnigmaView
SLOW_ROTOR = "EKMFLGDQVZNTOWYHXUSPAIBRCJ"
MEDIUM_ROTOR = "AJDKSIRUXBLHWTMCQGZNPYFVOE"
FAST_ROTOR = "BDFHJLCPRTXVZNYEIWGAKMUSQO"
REFLECTOR = "YRUHQSLDPXNGOKIETZJFMWBAVC"

class EnigmaModel:

    def __init__(self):
        """Creates a new EnigmaModel with no views."""
        self._views = [ ]
        self._keydown = {}
        self._lamps={}
        self._rotors = [("A"),("A"),("A")]  # In the stub version, all rotors are set to "A"
        for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ": 
            self._keydown[letter] = False # In the stub version, keys are never down
            self._lamps[letter] = False # In the stub version, lamps are always off
    
           # In the stub version, all rotors are set to "A" 
    def add_view(self, view):
                """Adds a view to this model."""
                self._views.append(view)

    def update(self):
            """Sends an update request to all the views."""
            for view in self._views:
                view.update()

    def is_key_down(self, letter):
        return self._keydown[letter]
  # In the stub version, keys are never down

    def is_lamp_on(self, letter):
        return self._lamps[letter]        # In the stub version, lamps are always off

    def key_pressed(self, letter):
        # You need to fill in this code
        self._keydown[letter] = True 
#milestone 6
        current=self._rotors[2] #
        pos=(ord(current)-ord('A'))
        pos=(pos+1)%26
        self._rotors[2]=chr(pos+ord('A'))
        if pos==0:
            current=self._rotors[1]
            pos=(ord(current)-ord('A'))
            pos=(pos+1)%26
            self._rotors[1]=chr(pos+ord('A'))
            if pos==0:
                current=self._rotors[0]
                pos=(ord(current)-ord('A'))
                pos=(pos+1)%26
                self._rotors[0]=chr(pos+ord('A'))
#milestone 5    

        fast_pos = self._rotors[2] # Get fast rotor position
        fast_offset = (ord(fast_pos) - ord('A')) # Calculate fast rotor offset
        pos = ord(letter) - ord('A') # Convert input letter to position 0-25
        pos = (pos + fast_offset) % 26 # Through fast rotor
        c_fast = FAST_ROTOR[pos] # Letter after fast rotor forward
        med_pos = self._rotors[1] # Get medium rotor position
        med_offset = (ord(med_pos) - ord('A')) # Calculate medium rotor offset
        pos = (ord(c_fast) - ord('A') + med_offset) % 26 # Through medium rotor
        c_med = MEDIUM_ROTOR[pos] # Letter after medium rotor forward
        slow_pos = self._rotors[0] # Get slow rotor position
        slow_offset = (ord(slow_pos) - ord('A')) # Calculate slow rotor offset
        pos = (ord(c_med) - ord('A') + slow_offset) % 26 # Through slow rotor
        c_slow = SLOW_ROTOR[pos] # Letter after slow rotor forward
        pos = (ord(c_slow) - ord('A') - slow_offset) % 26 # Backward through slow rotor
        c_slow_forward=SLOW_ROTOR[pos] # Letter after slow rotor forward
        pos=ord(c_slow_forward)-ord('A') # Find index of letter in SLOW_ROTOR
        c_reflected=REFLECTOR[pos] # Reflector step
        pos=SLOW_ROTOR.index(c_reflected) # Find index of letter in SLOW_ROTOR
        pos=(pos - slow_offset) % 26 # Final position after reflector
        c_slow_backward=chr(pos + ord('A')) # Final letter after slow rotor backward
        pos=MEDIUM_ROTOR.index(c_slow_backward) # Find index of letter in MEDIUM_ROTOR
        pos=(pos - med_offset) % 26 # Final position after slow rotor backward
        c_med_backward=chr(pos + ord('A'))# Final letter after medium rotor backward
        pos=FAST_ROTOR.index(c_med_backward)# Find index of letter in FAST_ROTOR
        pos=(pos - fast_offset) % 26 # Final position after all rotors
        encoded= chr(pos + ord('A')) # Final encoded letter
        self._lamps[encoded] = True # Turn on the lamp for the encoded letter
        self.update()

    def key_released(self, letter):
        # You need to fill in this 
        self._keydown[letter] = False  
        for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ": # Turn off all lamps
            self._lamps[ch] = False
        self.update()

    def get_rotor_letter(self, index):
        return self._rotors[index]
    
      # In the stub version, all rotors are set to "A"

    def rotor_clocked(self,index):
        current_letter=self._rotors[index]
        pos=(ord(current_letter)-ord('A'))
        pos=(pos+1)%26
        self._rotors[index]=chr(pos+ord('A'))
        self.update()

def enigma():
    """Runs the Enigma simulator."""
    model = EnigmaModel()
    view = EnigmaView(model)
    model.add_view(view)

if __name__== "__main__":
    enigma()
