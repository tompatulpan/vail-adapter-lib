"""
Async usage example with asyncio
"""

import asyncio
from vail_adapter_lib import PaddleManager

# Configuration
config = {
    'usb_hid': {
        'vendor_id': 0x2886,
        'product_id': 0x802f,
        'keyer_mode': 'iambic_b'
    },
    'vail_adapter': {
        'enabled': False,  # Using custom firmware with Python keyer
    }
}

async def main():
    paddle = PaddleManager(config)
    
    if not paddle.initialize():
        print("Failed to initialize paddle manager")
        return
    
    print(f"Paddle manager initialized ({paddle.get_firmware_type()} firmware)")
    print("Press paddles to test (Ctrl-C to exit)\n")
    
    try:
        while True:
            left, right = paddle.read_paddles()
            
            if left or right:
                print(f"Paddles: {'L' if left else '-'} {'R' if right else '-'}")
            
            await asyncio.sleep(0.001)  # 1ms polling
            
    except KeyboardInterrupt:
        print("\nExiting...")
    finally:
        paddle.close()

if __name__ == '__main__':
    asyncio.run(main())
