# THIS FILE LOOKS FOR NEW UPLOADED FILES TO CONVERT THEM TO REEL IF THEY ARE NOT ALREADY CONVERTED
import os
from text_to_audio import text_to_speech_file
import time
import subprocess

def text_to_audio(folder):
    print("TTA", folder)
    with open(f"user_uploads/{folder}/desc.txt") as f:
        text = f.read()
    print(text, folder)
    text_to_speech_file(text, folder)

def create_reel(folder):
    command = f'''ffmpeg -f concat -safe 0 -i user_uploads/{folder}/input.txt -i static/songs/1.mp3 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black" -c:v libx264 -c:a aac -shortest -r 30 -pix_fmt yuv420p static/reels/{folder}.mp4'''
    subprocess.run(command, shell=True, check=True)

    print("CR", folder)

if __name__ == "__main__":
    while True:
        print("processing queue...")
        with open("done.txt", "r")as f:
            done_folders = f.readlines()

        done_folders = [f.strip() for f in done_folders]
        folders = os.listdir("user_uploads")
        # print(folders, done_folders)
        for folder in folders:
            if folder not in done_folders:
                text_to_audio(folder) #GERERATE THE audio.mp3 FROM desc.txt
                create_reel(folder) #CONVERT IMAGES AND audio.mp3 INSIDE FOLDER INTO REEL
                with open("done.txt", "a") as f:
                    f.write(folder + "\n")
        time.sleep(4)