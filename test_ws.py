import asyncio
import websockets

async def test():
    try:
        async with websockets.connect('ws://localhost:8000/ws/detect/stream?token=null') as ws:
            print('Connected')
            message = await ws.recv()
            print(f'Received: {message}')
            await ws.close()
            print('Closed')
    except Exception as e:
        print(f"Error: {e}")

asyncio.run(test())
