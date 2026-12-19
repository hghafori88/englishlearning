# Child mobile application

Flutter child-facing app for Android and iOS. The current increment is a local, offline mini-lesson with tap-based answers and encouraging feedback.

## Current functionality

- English-first child home screen.
- Three local activity questions covering greetings, colours, and animals.
- Touch interaction; speaking is not required.
- Retry after an incorrect answer.
- Responsive layout within phone/tablet width constraints.
- No network, microphone, or AI provider is required for this starter activity.

## Honest scope boundary

This increment does not yet include parent sign-in, child selection, backend synchronization, audio playback/recording, AI teacher conversation, persistent progress, stories, or the full adventure map. The mini-lesson's completion message is only a session interaction result, not a proficiency or mastery claim.

## Bootstrap native platform folders

The platform wrapper folders are generated from the Flutter SDK to avoid checking in boilerplate that changes across Flutter releases.

### Windows PowerShell

From repository root:

```powershell
.scriptsootstrap_mobile.ps1
cd appsmobile
flutter pub get
flutter analyze
flutter test
flutter run
```

### macOS / Linux

```bash
bash scripts/bootstrap_mobile.sh
cd apps/mobile
flutter pub get
flutter analyze
flutter test
flutter run
```

The bootstrap creates Android and iOS native runner projects in `apps/mobile`.
