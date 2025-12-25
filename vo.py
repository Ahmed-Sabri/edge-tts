
import asyncio
import os
import edge_tts
import nest_asyncio

# Apply nest_asyncio to fix the event loop issue
nest_asyncio.apply()

async def generate_tts(text_file, voices_file):
    # Check if files exist
    if not os.path.exists(text_file):
        print(f"Error: {text_file} not found.")
        return
    if not os.path.exists(voices_file):
        print(f"Error: {voices_file} not found.")
        return
    
    # Read text
    with open(text_file, 'r', encoding='utf-8') as f:
        text = f.read().strip()
    if not text:
        print(f"Error: {text_file} is empty.")
        return
    
    # Read voices
    with open(voices_file, 'r', encoding='utf-8') as f:
        voices = [line.strip() for line in f if line.strip()]
    if not voices:
        print(f"Error: {voices_file} is empty or has no valid voices.")
        return
    
    # Generate audio for each voice (serial for simplicity, but could be parallel)
    for voice in voices:
        filename = f"{voice}-text.wav"
        try:
            communicate = edge_tts.Communicate(text, voice)
            await communicate.save(filename)
            print(f"Generated: {filename}")
        except Exception as e:
            print(f"Error generating audio for {voice}: {e}")

# Run the async function with the fix
asyncio.run(generate_tts('text.txt', 'voices.txt'))
