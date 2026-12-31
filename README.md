<h1 align="center">mechsim</h1>

<div align="center">
<p>
<a href="https://github.com/cjlangan/mechsim/stargazers"><img src="https://img.shields.io/github/stars/cjlangan/mechsim?style=for-the-badge&logo=starship&color=C9CBFF&logoColor=C9CBFF&labelColor=302D41" alt="stars"><a>&nbsp;&nbsp;
<a href="https://github.com/cjlangan/mechsim/"><img src="https://img.shields.io/github/repo-size/cjlangan/mechsim?style=for-the-badge&logo=hyprland&logoColor=f9e2af&label=Size&labelColor=302D41&color=f9e2af" alt="REPO SIZE"></a>&nbsp;&nbsp;
<a href="https://github.com/cjlangan/mechsim/releases"><img src="https://img.shields.io/github/v/release/cjlangan/mechsim?style=for-the-badge&logo=github&logoColor=eba0ac&label=Release&labelColor=302D41&color=eba0ac" alt="Releases"></a>&nbsp;&nbsp;
<a href="https://github.com/cjlangan/mechsim/blob/main/LICENSE"><img src="https://img.shields.io/github/license/cjlangan/mechsim?style=for-the-badge&logo=&color=CBA6F7&logoColor=CBA6F7&labelColor=302D41" alt="LICENSE"></a>&nbsp;&nbsp;
</p>
</div>

<p align="center">A CLI-Based Mechanical Keyboard Sound Simulator</p>

<br>

https://github.com/user-attachments/assets/91038538-c5f8-43c0-b2e1-7db099d85cf0

<div align="center">
<p align="center">The video shows just a few of the many options</p>
</div>

## What's new in 2.0.0

- **Runs in the background.** `mechsim on` starts the player and gives you your
  terminal back.
- **Remembers your settings** in a config file.
- **Low latency, no sudo.** A keystroke reaches the speaker in about 10 ms.

## Quick Usage Guide

```bash
mechsim on               # start in the background (eg-oreo at 50% by default)
mechsim packs            # list sound packs
mechsim pack turquoise   # switch packs
mechsim vol 60           # set the volume
mechsim mouse on         # add click and wheel sounds (off | toggle)
mechsim mousepack creamy-microswitch # choose the mouse sound pack
mechsim install <zip>    # install a custom pack downloaded from mechvibes.com
mechsim off              # stop
```

## Installation

### Arch Linux (AUR)

```bash
yay -S mechsim
```

### Build From Source

```bash
git clone https://github.com/cjlangan/mechsim
cd mechsim
make
sudo make install
```

### Input permission

mechsim reads your keyboard from `/dev/input`, so your user needs to be in the
`input` group. This is the only permission it needs.

```bash
sudo usermod -a -G input "$USER"   # log out and back in afterwards
```

Run `mechsim` as your normal user, not with `sudo`. Note that membership in the
`input` group lets any program running as you read your keystrokes.

## Commands

    Usage: mechsim COMMAND [ARG]

| command | what it does |
|---|---|
| `on` | start the background player |
| `off` | stop it |
| `toggle` | start it if stopped, stop it if running |
| `rest`, `restart` | restart and re-read the config (starts it if stopped) |
| `status` | show what is playing; exit status 0 if on, 1 if off |
| `packs`, `list` | list sound packs: `*` is selected, `(playing)` is in use |
| `pack [NAME]` | show or switch the sound pack |
| `install [ZIP] [NAME]` | install a custom sound pack downloaded from mechvibes.com |
| `mouse [on\|off\|toggle]` | show or set click and wheel sounds (off by default) |
| `mousepack [NAME\|none]` | show or set the mouse pack; naming one also turns mouse sounds on |
| `next`, `prev` | cycle through sound packs, skipping any that fail to load |
| `vol [N]`, `volume [N]` | show or set the volume, 0-100 |
| `help`, `-h`, `--help` | show help, including the paths in use |

Running `mechsim` with no command also shows the help.

Changes made with `pack`, `next`, `prev`, and `vol`, are
saved to your config. If the player is on, it restarts to apply them. If it is
off, they apply the next time you turn it on.
The same applies to `mouse` and `mousepack`.

```console
$ mechsim on
on (eg-oreo, 50%) pid 4213
$ mechsim status
on (pid 4213, pack eg-oreo, volume 50%)
```

## Mouse sounds

Mouse sounds are off by default. `mechsim mouse on` plays a sound for mouse
buttons and the scroll wheel. They come from the mouse pack only, never from the
keyboard pack. The default mouse pack is `creamy-microswitch`.

To choose a mouse pack:

```bash
mechsim mousepack          # list mouse packs
mechsim mousepack creamy-microswitch   # select one, which also turns mouse sounds on
mechsim mousepack none     # no mouse sounds
```

`mechsim install` adds keyboard packs only. To add a mouse pack, copy its folder
(`config.json` and audio files) into the mouse pack directory:

```bash
sudo cp -r my-mouse /usr/local/share/mechsim/mousepacks/
```

Recognised names in `config.json` are `MouseLeft`, `MouseRight`, `MouseMiddle`,
`MouseSide`, `MouseExtra`, `MouseWheelUp`, `MouseWheelDown`, `MouseWheelLeft`
and `MouseWheelRight`. Rename entries such as `Mouse4` or `Mouse5` to one of
these. A pack without release sounds is silent when a button is let go.

## Configuration

Settings live in `~/.config/mechsim/config`, or
`$XDG_CONFIG_HOME/mechsim/config` if that variable is set. A commented default is
created the first time you turn the player on or change a setting.

```bash
PACK=leobog-reaper
MOUSE=0
MOUSEPACK=creamy-microswitch
VOLUME=50
NOTIFY=1
```

| key | default | meaning |
|---|---|---|
| `PACK` | `leobog-reaper` | keyboard sound pack |
| `MOUSE` | `0` | `1` turns on mouse button and wheel sounds |
| `MOUSEPACK` | `creamy-microswitch` | mouse sound pack; empty means no mouse sounds |
| `VOLUME` | `50` | 0-100 |
| `NOTIFY` | `1` | `0` turns off desktop notifications |

After editing the file by hand, run `mechsim rest`. The file is read as plain
`KEY=value` lines, with optional quotes and comments. It is not run as a shell
script, so variables such as `$HOME` are not expanded.

## Keybinds and autostart

Hyprland (`hyprland.conf`):

```ini
exec-once = mechsim on
bind = SUPER, F10, exec, mechsim toggle
bind = SUPER, F11, exec, mechsim next
```

Sway or i3:

```
exec mechsim on
bindsym $mod+F10 exec mechsim toggle
bindsym $mod+F11 exec mechsim next
```

At login, `mechsim on` retries for up to 20 seconds while the audio server
starts.

Desktop notifications are sent with `notify-send` when it is installed.

## Available Sounds

All 20 packs, ordered from deep thock to sharp click. The numbers are measured
with `sox stat` on a real click from each pack. **bright Hz** is rough spectral
frequency, **peak** is amplitude, so you can compare loudness without turning
the volume up and down.

| pack | bright Hz | length | peak |
|---|---:|---:|---|
| creamy-generic | 1310 | 58 ms | 0.07 |
| nk-cream | 1750 | 185 ms | 0.09 |
| cherrymx-red-abs | 1840 | 151 ms | 0.17 |
| cherrymx-red-pbt | 1840 | 158 ms | 0.34 |
| holy-pandas | 2450 | 104 ms | 0.23 |
| topre-purple-hybrid-pbt | 2880 | 177 ms | 0.19 |
| cherrymx-black-pbt | 2990 | 160 ms | 0.40 |
| turquoise | 3020 | 130 ms | 0.26 |
| cherrymx-black-abs | 3020 | 99 ms | 0.39 |
| eg-oreo | 3200 | 109 ms | 0.13 |
| cream-travel | 3240 | 104 ms | 0.12 |
| mxblack-travel | 3300 | 104 ms | 0.41 |
| cherrymx-blue-pbt | 3380 | 164 ms | 0.43 |
| cherrymx-brown-pbt | 3420 | 198 ms | 0.30 |
| mxbrown-travel | 3440 | 130 ms | 0.28 |
| leobog-reaper | 3480 | 81 ms | 0.42 |
| eg-crystal-purple | 3800 | 129 ms | 0.12 |
| mxblue-travel | 3830 | 104 ms | 0.45 |
| cherrymx-brown-abs | 4400 | 167 ms | 0.93 |
| cherrymx-blue-abs | 5950 | 196 ms | 0.91 |

Packs differ a lot in loudness (peak 0.07 to 0.93), so adjust volume when you
switch between them.

## Troubleshooting

The player writes its log to `$XDG_RUNTIME_DIR/mechsim.log`, which starts fresh
each time the player starts. Without `XDG_RUNTIME_DIR`, look in `/run/user/<uid>/`
or `/tmp/mechsim-<uid>/`.

| problem | try |
|---|---|
| no mouse sounds | run `mechsim mouse on`; touchpad tap-to-click is not picked up |
| `no readable keyboard devices` | add yourself to the [input group](#input-permission), then log out and back in |
| `no such sound pack` | run `mechsim packs`; `mechsim help` shows which directory is searched |
| `cannot open audio output` | check that PulseAudio, or PipeWire with `pipewire-pulse`, is running |
| sounds play twice | an older player is still running: `pkill -x mechsim`, then `mechsim on` |

Developers can set `MECHSIM_TRACE=1` when starting the player to log key and mix
timestamps for latency measurements.

## Dependencies

- build-essential
- pkg-config
- libpulse-dev
- libsndfile1-dev
- libnotify-bin (optional, for notifications)

## License

MIT, as upstream. Sound packs come from [Mechvibes](https://github.com/hainguyents13/mechvibes).