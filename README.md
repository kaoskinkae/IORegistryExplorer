# IORegistryExplorer

**Apple** created IORegistryExplorer and its interface. This independent community translation supports **3.0.2 (build 14)**. Apple has not endorsed this project.

[Release 3.0.2-beta1](https://github.com/kaoskinkae/IORegistryExplorer/releases/tag/v3.0.2-beta1) · [Download ZIP](https://github.com/kaoskinkae/IORegistryExplorer/releases/download/v3.0.2-beta1/IORegistryExplorer-3.0.2-beta1.zip) · [Instalación en castellano](INSTALACION.md) · [Versions and Tahoe crash notes](https://github.com/kaoskinkae/IORegistryExplorer-Info)

## Beta 1 · 13 December 2026

The Spanish menus cover navigation, bookmarks, searches, preferences and property formatting. Error messages and tooltips are also translated. Registry keys, class names and technical search terms retain their original spelling.

The maintainer confirmed the translation worked on one Mac running Tahoe. The generator reproduced all 11 tested files byte for byte. Other builds remain untested. The existing Tahoe crash can still occur.

## Build locally

The ZIP contains Spanish text and a Python script. You supply the Apple application. The script checks SHA-256 hashes of nine interface files and two string tables before writing a new `es.lproj` folder next to the script. It leaves the installed app untouched.

1. Extract the ZIP and open Terminal in the extracted folder.
2. Run `python3 traducir.py` with Python 3.8 or later. For a custom location, run `python3 traducir.py "/path/to/IORegistryExplorer.app"`.
3. Quit the app, duplicate it and copy the generated folder into the duplicate’s `Contents/Resources`. Keep the English resources.
4. Open the duplicate with Spanish selected. If macOS rejects the modified signature, return to the original app and keep system protections enabled.

## Credits and feedback

**Apple** owns the original software and resources. [utopia-team](https://github.com/utopia-team/IORegistryExplorer) maintains an archive of earlier packages. This repository distributes the community translation instructions and generator only.

[Report a translation issue](https://github.com/kaoskinkae/IORegistryExplorer/issues/new) with the menu name and suggested wording. Please omit personal details and registry dumps.

<sub>Spanish localization and testing · [kaoskinkae](https://github.com/kaoskinkae)</sub>
