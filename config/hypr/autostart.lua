-------------------
---- AUTOSTART ----
-------------------

-- See https://wiki.hypr.land/Configuring/Basics/Autostart/

-- Autostart necessary processes (like notifications daemons, status bars, etc.)
-- Or execute your favorite apps at launch like this:

hl.on("hyprland.start", function ()
  hl.exec_cmd("exec noctalia")
  hl.exec_cmd("systemctl --user start hyprpolkitagent")
  hl.exec_cmd("~/.local/bin/sunshine-start.sh")
  -- Secret Service (Chrome, Insync, ...): gnome-keyring, unlocked at login
  -- by pam_gnome_keyring in /etc/pam.d/greetd. KWallet stays for Plasma.
  -- Fallback to KWallet only while gnome-keyring is not installed yet.
  hl.exec_cmd([[sh -c 'if command -v gnome-keyring-daemon >/dev/null; then gnome-keyring-daemon --start --components=secrets; else /usr/lib/pam_kwallet_init; qdbus6 org.kde.kwalletd6 /modules/kwalletd6 org.kde.KWallet.open kdewallet 0 login; fi']])
end)
