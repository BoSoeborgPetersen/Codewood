# Codewood

A code-breaking game for Windows: find the secret colors, and the order that they are in, on a wooden board with a cup of cappuccino beside it.

It's a WinUI 3 desktop app (.NET 11, Windows App SDK 2), and it's free, without ads or tracking.

## Build and run

Requires Windows 10 1809 (build 17763) or later and the .NET 11 SDK, or Visual Studio 2026 with the WinUI workload.

- **Visual Studio:** open `src/Codewood.slnx`, and run the `Codewood (Package)` profile.
- **Command line (unpackaged):**

  ```bash
  dotnet run --project src/Codewood -p:Platform=x64 -p:WindowsPackageType=None --launch-profile "Codewood (Unpackaged)"
  ```

  `WindowsPackageType=None` is needed, because the project is packaged as MSIX by default. The matching Windows App Runtime must be installed.

## Install

To install the app without the Microsoft Store, open a terminal as administrator in this folder, and run:

```bash
powershell -ExecutionPolicy Bypass -File install.ps1
```

This builds the app, signs it with a certificate that it creates for you, and makes this computer trust that certificate. Uninstall the app like any other app, and do that before you install it from the Store, because Windows sees them as the same app. The certificate then stays in *Trusted People*, where `certlm.msc` can remove it.

## Test

The game itself is in `Codewood.Core`, which doesn't depend on Windows, so its tests run on any platform:

```bash
dotnet test src/Codewood.Tests
```

The number of rows, holes and colors can be changed in `src/Codewood/appsettings.json`.

## Artwork

The pictures and icons are made by the scripts in `artwork`. To change one, edit its script and run it with [uv](https://docs.astral.sh/uv/), for example:

```bash
uv run artwork/cup.py
```

## Microsoft Store

[store/README.md](store/README.md) has the steps for publishing the app, and the texts and pictures for its page in the Store.

## Credits

Codewood is inspired by *Mastermind*, the board game that Mordecai Meirowitz invented and Invicta Plastics first published in the 1970s, and by the older pencil and paper game *Bulls and Cows*.

Mastermind is a trademark of its owner. Codewood is an independent game, which isn't made, sponsored or approved by the owner of that trademark. All code, pictures and texts were made for Codewood.

The words in the Store pictures use the font [Gelasio](https://fonts.google.com/specimen/Gelasio) by Eben Sorkin, under the SIL Open Font License.

## License

Codewood is under the [MIT License](LICENSE.txt). The app also includes components from Microsoft and others, which have [their own licenses](THIRD-PARTY-NOTICES.txt).

The app doesn't collect any information about you. See the [privacy policy](PRIVACY.md).
