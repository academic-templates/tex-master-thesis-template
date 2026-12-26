Fonts used by the `terminal` environment (see `styles/customterminal.sty`), in order to look like the default terminal of Ubuntu.

- `UbuntuSansMono-R.ttf`, `UbuntuSansMono-B.ttf`: text of the terminal
- `UbuntuSans-B.ttf`: title of the window

Copyright 2010-2022 Canonical Ltd. Licensed under the Ubuntu Font Licence 1.0 (see `LICENCE.txt`).

These are modified versions of the variable fonts of the Ubuntu Font Family: they are static instances (required by pdfTeX) restricted to Latin characters, and renamed "derivative Terminal" as required by the licence. The `.tfm` files are generated with `ttf2tfm <font>.ttf -q -T terminal.enc <name>.tfm`.
