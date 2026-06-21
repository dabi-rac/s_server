import asyncio
import websockets
import os


connected_clients = set()

async def handler(websocket):
   
    connected_clients.add(websocket)
    print(f"Nuovo giocatore connesso! Totale: {len(connected_clients)}")
    
    try:
        async for message in websocket:
            for client in connected_clients:
                if client != websocket:
                    await client.send(message)
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        connected_clients.remove(websocket)
        print("Giocatore disconnesso.")

async def main():
    port = int(os.environ.get("PORT", 10000))
    async with websockets.serve(handler, "0.0.0.0", port):
        print(f"Signaling Server operativo sulla porta {port}...")
        await asyncio.Future()  

if __name__ == "__main__":
    asyncio.run(main())
