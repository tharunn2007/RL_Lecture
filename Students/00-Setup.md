# 00 - Setup before the workshop

Extract the downloaded ZIP completely or use your local Git clone. Open the Students folder and open Start-here.html in your browser. Keep Reference beside the numbered folders.

## Windows

Install Python 3.10 or newer from https://www.python.org/downloads/ with Tcl/Tk support. Reopen the terminal.

```powershell
py -3 --version
py -3 -m tkinter
```

Close the small test window. In each numbered folder run `py -3 run.py`. If the py launcher is unavailable, use `python` with the same arguments.

## macOS

Install Python 3.10 or newer from https://www.python.org/downloads/ with Tk support. If using Homebrew Python, install its matching python-tk formula if needed.

```bash
python3 --version
python3 -m tkinter
```

Close the small test window. Run `python3 run.py` inside each numbered folder.

## Linux

Identify your distribution first.

```bash
cat /etc/os-release
python3 --version
python3 -m tkinter
```

If Python 3.10+ and the Tk test window work, skip installation. Otherwise choose the command for your own distribution, using the system Python.

| Distribution | Package manager | Install command |
|---|---|---|
| Ubuntu, Debian, Linux Mint, Kali, Pop!_OS | apt | `sudo apt update` then `sudo apt install python3 python3-tk` |
| Fedora, Nobara, supported RHEL-family versions | dnf | `sudo dnf install python3 python3-tkinter` |
| Arch Linux, Manjaro, EndeavourOS | pacman | `sudo pacman -Syu python tk` |
| openSUSE | zypper | `sudo zypper install python3 python3-tk` |

On openSUSE, if the generic Tk package is unavailable, use `zypper search '*-tk'` and select the package matching your Python version (for example python311-tk for Python 3.11). On older enterprise distributions, install an available Python 3.10+ and its matching Tk package. If you use uv, pyenv, Conda or another separately installed Python, verify Tk with that interpreter or select the system interpreter in VS Code.

Package references: [Ubuntu](https://packages.ubuntu.com/search?keywords=python3-tk), [Debian](https://packages.debian.org/trixie/python3-tk), [Fedora](https://packages.fedoraproject.org/pkgs/python3.14/python3-tkinter/), [Arch](https://archlinux.org/packages/core/x86_64/python/), [openSUSE](https://forums.opensuse.org/t/how-to-install-tkinter-for-python3-x-on-opensuse-tumbleweed/180984).

Retest the version and Tk window. Close the test window and run `python3 run.py` inside each numbered folder.

## Begin

1. Open Start-here.html to play the lake.
2. Open folder 01-Lake and run run.py.
3. Follow the remaining folders in numerical order.
4. Steps 06 and 07 show live graphical training. If the window is unavailable, the scripts automatically continue in the terminal.

In VS Code, open run.py and select Run Without Debugging (Ctrl+F5). No pip packages are needed for this project; the optional graphical view uses the Python Tk module.
