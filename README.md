# Nexo Herramientas (mobile)

Android and iOS app (Capacitor) that bundles three free, offline tools: UTM link builder, email signature generator and automation ROI calculator. Data stays on the device. On mobile, "download" opens the system share sheet.

App móvil (Capacitor) para Android e iOS con tres herramientas gratuitas que funcionan sin internet. Los datos quedan en el dispositivo; en el móvil, "descargar" abre el menú de compartir del sistema.

## Structure
- `www/`: the web app (pre-built from the single-file tools in [nexo-free-tools](https://github.com/marcelostekar/nexo-free-tools)).
- `src/native.js`: native layer (Filesystem + Share).
- `android/`: Android project. `assets/`: icon sources.
- `.github/workflows/mobile-build.yml`: builds a debug APK on Ubuntu and an unsigned iOS Simulator build on macOS.

## Build
```
npm ci
npx cap sync android
cd android && ./gradlew assembleDebug      # needs JDK 21 and Android SDK 35
```
iOS builds need macOS (the workflow does this in CI). Store releases need signing keys, which are not in this repository.

## Notes
Informational tools, not professional advice. Built with AI assistance and tested by the author. License: MIT. Author: Marcelo Stekar · [Nexo Audit](https://nexoaudit.com)
