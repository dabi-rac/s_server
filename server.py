import asyncio
import websockets
import os

# Qui salviamo le connessioni dei giocatori
connected_clients = set()

async def handler(websocket):
    # Appena un giocatore si connette, lo aggiungiamo alla lista
    connected_clients.add(websocket)
    print(f"Nuovo giocatore connesso! Totale: {len(connected_clients)}")
    
    try:
        # Il server resta in ascolto dei pacchetti (offerte WebRTC)
        async for message in websocket:
            # Inoltra il pacchetto all'altro giocatore
            for client in connected_clients:
                if client != websocket:
                    await client.send(message)
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        # Se un giocatore chiude la pagina web, lo rimuoviamo
        connected_clients.remove(websocket)
        print("Giocatore disconnesso.")

async def main():
    # Render assegna dinamicamente una porta, quindi la leggiamo dall'ambiente
    port = int(os.environ.get("PORT", 10000))
    async with websockets.serve(handler, "0.0.0.0", port):
        print(f"Signaling Server operativo sulla porta {port}...")
        await asyncio.Future()  # Mantiene il server acceso all'infinito

if __name__ == "__main__":
    asyncio.run(main())