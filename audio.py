from mutagen import File
from pydub import AudioSegment


# --- PART 1: Use Mutagen to Read/Edit Metadata ---
file_path = "audio_file.mp3"
audio_metadata = File(file_path)

if audio_metadata is not None:
    # Read technical info
    duration = audio_metadata.info.length
    bitrate = audio_metadata.info.bitrate
    print(f"Duration: {duration:.2f}s | Bitrate: {bitrate/1000}kbps")

    # Read/Edit Tags (Artist, Title, etc.)
    # Note: MP3 tags are often in audio_metadata.tags
    print("Current Tags:", audio_metadata.tags.pprint())

# --- PART 2: Use PyDub for WAV Conversion ---
# Load the source file
sound = AudioSegment.from_file(file_path)

# Export as WAV
output_path = "converted_song.wav"
sound.export(output_path, format="wav")

print(f"Successfully converted '{file_path}' to '{output_path}'")
