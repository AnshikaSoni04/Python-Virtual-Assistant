# Python Virtual Assistant

A simple command-line assistant that greets you with speech and takes typed commands. It can open websites, search Google, launch Notepad, Calculator and Paint (Windows only), and tell you the time or date.

## Features

- Spoken greetings and responses (text-to-speech)
- Opens popular websites in your default browser
- Searches Google with `search <words>`
- Opens Notepad, Calculator and Paint (Windows only)
- Shows and speaks the current time and date
- Built-in `help` command

## Requirements

- Python 3.6 or later
- [pyttsx3](https://pypi.org/project/pyttsx3/)
- An internet connection for opening websites

`datetime` and `webbrowser` come with Python.

## Installation

```bash
pip install pyttsx3
```

On Linux, you may also need a speech engine:

```bash
sudo apt install espeak-ng
```

## Usage

Run the script (replace `main.py` with your file name):

```bash
python main.py
```

After the greeting, type a command and press Enter. Type `exit` to quit.

## Commands

Commands are not case-sensitive.

| Command | Action |
|---|---|
| `google` | Opens Google |
| `youtube` | Opens YouTube |
| `sstc` | Opens the SSTC website |
| `instagram` | Opens Instagram |
| `spotify` | Opens Spotify |
| `twitter` | Opens Twitter |
| `linkedin` | Opens LinkedIn |
| `email` | Opens the Gmail inbox |
| `notepad`, `calculator`, `paint` | Opens the app (Windows only) |
| `search <words>` | Searches Google for those words |
| `time` | Shows the current time |
| `date` | Shows today's date |
| `help` | Lists commands |
| `exit` | Says goodbye and closes |

## Known Limitations

- Input is typed; there is no voice recognition.

## Future Improvements

- Add voice input
