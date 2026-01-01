"""
MIDI configuration example for Vail adapter firmware
"""

from vail_adapter_lib import VailMIDIConfig, frequency_to_midi_note, MIDI_AVAILABLE

if not MIDI_AVAILABLE:
    print("Error: MIDI library not available")
    print("Install with: pip install mido python-rtmidi")
    exit(1)

def main():
    # Create MIDI config
    config = VailMIDIConfig()
    
    # Find Vail adapter
    device_name = config.find_vail_adapter()
    if not device_name:
        print("Vail adapter MIDI device not found")
        print("Make sure Vail firmware is installed (not custom firmware)")
        return
    
    print(f"Found Vail adapter: {device_name}")
    
    # Open MIDI port
    if not config.open():
        print("Failed to open MIDI port")
        return
    
    print("\nConfiguring Vail adapter...")
    
    # Set keyer mode (8 = Iambic B Vail style)
    config.set_keyer_mode(8)
    print("  Keyer mode: 8 (Iambic B Vail style)")
    
    # Set speed (25 WPM)
    config.set_speed(25)
    print("  Speed: 25 WPM")
    
    # Set sidetone frequency (600 Hz)
    note = frequency_to_midi_note(600)
    config.set_sidetone_note(note)
    print(f"  Sidetone: MIDI note {note} (~600 Hz)")
    
    # Set output mode (keyboard)
    config.set_output_mode("keyboard")
    print("  Output mode: keyboard (Left/Right Ctrl)")
    
    print("\nConfiguration complete!")
    print("Settings stored in EEPROM and will persist across power cycles.")
    
    # Close MIDI port
    config.close()

if __name__ == '__main__':
    main()
