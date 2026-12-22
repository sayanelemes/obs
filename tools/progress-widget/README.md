# Виджет прогресса для Arch Linux

Показывает прогресс прямо из этого хранилища: сколько занятий с `done: true`, сколько сделано на этой неделе из 5 и какое занятие следующее.

```
Пентест 1/90 ▓░░░░░░░░░ · THM 3 · дневник 1 · неделя 0/5 · дальше занятие 02: OSI and TCP-IP
```

«THM» — отмеченные строки `- [x]` в `10 TryHackMe/Rooms.md`, «дневник» — заметки вида `2026-12-21.md` в `09 Diary`.

«Неделя» считает занятия, у которых в свойстве `date` стоит дата с понедельника этой недели. Когда отмечаешь занятие, ставь дату (Claude ставит её сам, когда ты пишешь «сделал день N»).

«Серия» (ударный режим) считает дни с занятиями подряд. План — 5 занятий в неделю, поэтому 2 пропуска за неделю (пн–вс) серию не рвут, а третий сжигает.

## Автообновление

`pentest-progress.py --update` ставит `done` занятиям, чья комната (свойство `room`) отмечена в `10 TryHackMe/Rooms.md`, и пересчитывает цифры в `README.md` и на `Start Here`. Текст между метками `start` и `end` там руками не правь, он перезапишется.

Запускать вручную не нужно: это делают `sync.sh` и GitHub Actions после каждого push в `main`.

## Установка

1. Сделай ссылку на скрипт (если хранилище не в `~/obs`, поправь путь). Со ссылкой виджет обновляется вместе с хранилищем:

```
mkdir -p ~/.local/bin
ln -sf ~/obs/tools/progress-widget/pentest-progress.py ~/.local/bin/pentest-progress.py
```

2. Если хранилище лежит не в `~/obs`, укажи путь (например в `~/.bashrc` или `~/.zshrc`, а для waybar лучше в конфиге запуска сессии):

```
export OBS_VAULT="$HOME/путь/к/obs"
```

3. Проверь:

```
pentest-progress.py
```

Дальше выбери то, чем пользуешься.

### Waybar (Hyprland, Sway, Omarchy)
Вставь блок из `waybar-module.jsonc` в `~/.config/waybar/config.jsonc`, добавь `"custom/pentest"` в `modules-right`. Содержимое `waybar-style.css` добавь в конец `~/.config/waybar/style.css`, затем:

```
killall waybar; waybar &
```

При наведении открывается карточка: прогресс, этап, следующее занятие и его комната TryHackMe. Клик показывает уведомление.

### Polybar (i3, bspwm)
Вставь блок из `polybar-module.ini` в `~/.config/polybar/config.ini`, добавь `pentest` в `modules-right` и перезапусти polybar.

### Conky (виджет на рабочем столе)

```
sudo pacman -S conky ttf-jetbrains-mono
mkdir -p ~/.config/conky
cp tools/progress-widget/conky.conf ~/.config/conky/pentest.conf
conky -c ~/.config/conky/pentest.conf &
```

На Wayland conky может показываться не везде, там удобнее waybar.

### Уведомление каждый вечер в 19:00

```
mkdir -p ~/.config/systemd/user
cp tools/progress-widget/pentest-reminder.* ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now pentest-reminder.timer
```

Нужен `notify-send` (пакет `libnotify`) и любой демон уведомлений (mako, dunst, swaync). Время меняется в `pentest-reminder.timer`.
