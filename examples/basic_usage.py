"""
Basic usage example for vail-adapter-lib
"""

import time
from vail_adapter_lib import PaddleManager

# Configuration
config = {
    'usb_hid': {
        'vendor_id': 0x2886,  # XIAO SAMD21
        'product_id': 0x802f,
        'keyer_mode': 'straight'  # or 'iambic_a', 'iambic_b'
    },
    'vail_adapter': {
        'enabled': True,      # Set to False for custom firmware
        'keyer_mode': 8,      # Iambic B (0-9)
        'speed_wpm': 25,
        'sidetone_note': 73,  # ~600 Hz
        'output_mode': 'keyboard'
    }
}

def main():
    # Initialize paddle manager
    paddle = PaddleManager(config)
    
    if not paddle.initialize():
        print("Failed to initialize paddle manager")
        return
    
    print(f"Paddle manager initialized")
    print(f"Firmware type: {paddle.get_firmware_type()}")
    print(f"Needs Python keyer: {paddle.needs_python_keyer()}")
    print()
    print("Press paddles to test (Ctrl-C to exit)")
    print()
    
    try:
        while True:
            left, right = paddle.read_paddles()
            
            if left or right:
                print(f"Paddles: {'L' if left else '-'} {'R' if right else '-'}")
            
            time.sleep(0.001)  # 1ms polling
            
    except KeyboardInterrupt:
        print("\nExiting...")
    finally:
        paddle.close()

if __name__ == '__main__':
    main()
