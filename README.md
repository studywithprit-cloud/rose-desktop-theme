# Rose Desktop Theme

A compact pink color palette and stylesheet for experimenting with a desktop music client’s appearance.

**CSS · INI palette**

## How it works

`color.ini` defines named colors. `user.css` adjusts typography and application-specific selectors. The files need a compatible host to take effect.

## Inspect the project

Inspect the theme files in PowerShell before applying them to a disposable profile.

```powershell
Get-Content color.ini
Get-Content user.css
```

## What to check

Compare the highlight and active button colors with the background. Check normal, hover and selected states after applying the theme.

## Scope and limitations

Host selectors may change between releases. Save the current theme before switching.

## Preview without installing

Run python -m http.server 8080 --bind 127.0.0.1 and open [the local preview](http://127.0.0.1:8080/preview.html). The page reads color.ini, applies user.css and lets you test hover, keyboard focus and selected states. It has no playback or account integration.

Run python -m unittest -v to validate hex values and eight text and background combinations against a minimum contrast ratio of 4.5. Check the actual host separately before distribution.

## Preview notes

The standalone browser preview lists the color tokens directly from color.ini. Select a swatch value with Tab or a click to copy it manually. Desktop client integration is unverified.
