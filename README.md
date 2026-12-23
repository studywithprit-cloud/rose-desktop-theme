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
