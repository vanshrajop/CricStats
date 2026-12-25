
# CricStats

CricStats is a Python desktop app that calculates a batter’s strike rate for one innings. It uses Tkinter for the input boxes, buttons and scorecard.

## Try an innings

Enter **Vansh** as the player, **50** runs and **30** balls. Click **Calculate**. The scorecard should show **166.67**.

Strike rate measures runs scored per 100 balls. The app calculates it with `(runs / balls) * 100` and displays two decimal places.

| Runs | Balls | Expected result |
| ---: | ---: | --- |
| 50 | 30 | 166.67 |
| 24 | 24 | 100.00 |
| 0 | 6 | 0.00 |
| 0 | 0 | No strike rate because division by zero is undefined |

Use whole numbers for runs and balls. Click **Clear** to reset the form. The app does not save innings between sessions.

## Run on Windows

Use Python 3 with Tkinter. Open `main.py` in IDLE and press **F5**, or run this command from the project folder in PowerShell.

```powershell
py main.py
```

If your file is named `CricStats_GUI.py`, use that filename in place of `main.py` throughout this guide.

## Run in GitHub Codespaces

Tkinter needs a display. These steps use a virtual display and a browser viewer in an Ubuntu or Debian codespace.

### 1. Install the packages

```bash
sudo apt update
sudo apt install -y python3-tk xvfb x11vnc novnc websockify
```

### 2. Start the display and viewer

Run these commands in the same terminal. When prompted, choose a separate VNC password.

```bash
x11vnc -storepasswd
export DISPLAY=:99
Xvfb :99 -screen 0 1280x720x24 -nolisten tcp &
sleep 2
x11vnc -display :99 -localhost -rfbport 5900 -usepw -forever &
websockify --web=/usr/share/novnc/ 6080 localhost:5900 &
/usr/bin/python3 main.py
```

### 3. Open the app

1. Open the **Ports** tab. If port **6080** is missing, select **Forward a Port** and enter **6080**.
2. Keep **6080** private. Leave **5900** unforwarded.
3. Open the forwarded address in your browser and go to `/vnc.html` on that address.
4. Click **Connect** and enter the VNC password.

While the display and viewer are still running, reopen the app with `DISPLAY=:99 /usr/bin/python3 main.py`. After a codespace restart, repeat step 2 starting at `export DISPLAY=:99`.

[GitHub guide to forwarding ports](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace)

## How the code works

- `main()` creates the window and starts the Tkinter event loop.
- `calculate()` reads the fields with `.get()`, checks the inputs and updates the scorecard.
- `clear()` removes the entries and resets the result.
