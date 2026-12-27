# Publishing Codewood in the Microsoft Store

## The first time

1. **Create a developer account** at [storedeveloper.microsoft.com](https://storedeveloper.microsoft.com). Choose an individual account, which is free. It needs a personal Microsoft account and a check of your ID.
2. **Reserve the name** *Codewood* in [Partner Center](https://partner.microsoft.com/dashboard): *Apps and games* > *New product* > *MSIX or PWA app*. Do this before anything else, because it shows whether the name is free.
3. **Copy the identity.** Under *Product identity*, Partner Center shows three values. Put them in `src/Codewood/Package.appxmanifest`:

   | Partner Center | Package.appxmanifest |
   |---|---|
   | Package/Identity/Name | `Name` in `Identity` |
   | Package/Identity/Publisher | `Publisher` in `Identity` |
   | Package/Properties/PublisherDisplayName | `PublisherDisplayName` in `Properties` |

4. **Make this repository public**, so that the link to the privacy policy works.
5. **Get the package.** Push the change, and download *store-package* from the newest run under *Actions*. Or build it here, which makes `store/output/Codewood_1.0.0.0.msixbundle`:

   ```bash
   powershell -ExecutionPolicy Bypass -File store\build.ps1
   ```

6. **Start a submission** and fill it in with the texts below.

## A new version

Raise `Version` in `Package.appxmanifest`, but leave the last number at 0, because the Store uses it. Then get a new package, and make a new submission with it.

## What to fill in

### Pricing and availability

Free, in all markets.

### Properties

| | |
|---|---|
| Category | Games, and then Puzzle & trivia |
| Does it collect personal information? | No |
| Privacy policy | https://github.com/BoSoeborgPetersen/Codewood/blob/main/PRIVACY.md |
| Website | https://github.com/BoSoeborgPetersen/Codewood |
| Support contact | https://github.com/BoSoeborgPetersen/Codewood/issues |

### Age ratings

Answer *No* to everything: there is no violence, gambling, chat, purchases, location or shared content.

### Submission options

*Why does it need `runFullTrust`?*

> Codewood is a desktop app made with WinUI 3 and the Windows App SDK, and packaged as MSIX. Apps of this kind need runFullTrust to start. It isn't used for anything else.

*Notes for certification:*

> The game needs no account and no internet. Pick colors at the bottom of the board, and check the guess with the green button.

### Store listing (English, United States)

Don't use the names of other games here. The Store doesn't allow that, and it could look like Codewood is made by their owners.

**Description**

> Someone has hidden a row of colors under the brass lid. Can you find out which ones, and in what order?
>
> Codewood is a classic code-breaking game on a wooden board, with a cup of cappuccino beside it. Make a guess, look at the pins, and work out the rest. A black pin means right color, right place. A white pin means right color, wrong place. But the pins don't tell which hole they are about!
>
> Every game has a new code, and takes a few minutes. Play it as it is, or change the house rules: with or without repeated colors, and with or without empty holes.
>
> Codewood is free. It has no ads, no purchases and no accounts, it works without the internet, and it doesn't collect anything about you.

**Short description**

> Crack the secret color code on a cozy wooden board. A classic code-breaking game, free and without ads.

**Product features**

- A new secret code in every game
- House rules: choose if colors can repeat, and if holes can be empty
- Play with the mouse, touch or only the keyboard
- Works with screen readers
- No ads, purchases, accounts or tracking
- Works without the internet

**Search terms**

- code breaker
- logic puzzle
- color code
- board game
- brain teaser
- deduction
- pegs

**Copyright and trademark info**

> © 2023-2026 Bo Søborg Petersen

**Additional license terms**

Leave this empty. Microsoft's standard terms then apply to the app, which its components from Microsoft need.

**Pictures**

| Where | File |
|---|---|
| Desktop screenshots | `screenshots` |
| 9:16 poster art | `images/poster.png` |
| 1:1 box art | `images/box.png` |
| 1:1 app tile icon | `images/tile.png` |
| 16:9 super hero art | `images/hero.png` |

`artwork/store.py` makes the ones in `images`.
