# Ironized MobileGlues 26.12

This branch is an experimental FCL renderer-plugin build based on upstream MobileGlues 2.0.1.

- Upstream source is pinned as the `backends/MobileGlues` git submodule.
- CI builds only `arm64-v8a` using NDK 27.3.13750724.
- The plugin advertises `opengles3_mobileglues` and `libmobileglues.so` for GL/EGL.
- The original `main` branch and its Zink renderer are unchanged.

This is an integration/build test, not yet a verified fix for Sodium's missing terrain.
The Sodium shader path still needs device-side validation against Minecraft 26.3 and the user's FCL setup.
