# Ironized Zink Enhanced 1.1.1-dev

Experimental development build focused on testing the original Ironized Zink renderer with Fold Craft Launcher (FCL) 1.3.5.0 on Android ARM64/Mali devices.

## Changes in this branch
- Uses application ID `com.goydevv.ironizedzink.enhanced`, so the original app can remain installed alongside this build.
- Updates the Android app label and FCL/Zalith renderer display name to **Ironized Zink Enhanced**.
- Updates the OpenGL renderer string shown by the driver.
- Keeps the original Mesa/Zink rendering environment and presets unchanged pending diagnosis of the GLSL 330 vs OpenGL ES 3.2 compiler mismatch.

## Target test configuration
- Fold Craft Launcher 1.3.5.0
- Minecraft 26.3
- Java 25
- Android ARM64 / Mali-G57 MC2

## Important
This is an experimental compatibility build. A successful Android APK build does not prove that Minecraft will launch or render correctly on a particular device. Runtime validation with FCL logs is still required. No 60 FPS guarantee is made.
