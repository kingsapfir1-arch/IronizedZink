# Ironized Zink Mali Compatibility

A focused Android renderer-plugin build derived from Ironized Zink for testing the Zink + Vulkan path on Mali GPUs with Fold Craft Launcher.

## Target configuration

- Launcher: Fold Craft Launcher 1.3.5.0
- Device target: ARM64 Mali-G57 MC2
- Minecraft target: 26.3 (runtime compatibility is not yet confirmed)
- Renderer path: `vulkan_zink`
- Exposed desktop API target: OpenGL 3.3 / GLSL 330
- Translation: Mesa Zink translates desktop OpenGL calls to the device Vulkan driver

The Mali GPU does **not** need native desktop OpenGL support. Vulkan availability and the actual Zink context must be confirmed in the game log.

## Scope

This build intentionally exposes one fixed OpenGL profile (3.3 / GLSL 330) and one renderer path (`vulkan_zink`). It does not offer 4.x profiles or unrelated renderer backends. Performance toggles remain conservative; no 60 FPS guarantee is made.

## Important diagnostic

If the game log still reports an OpenGL ES 3.2 context or says that GLSL 330 is unsupported by an ES 320 compiler, then the launcher has not delivered the intended desktop-GL-over-Zink context. Changing version strings alone cannot fix that; the bridge / native library loading path must be investigated.

## Build

GitHub Actions builds the debug APK. The output artifact is uploaded as `ironized-zink-debug`.

## Credits and license

This project retains the upstream Ironized Zink / Mesa / Zink / FCL attributions and GPL-3.0 licensing. See `CREDITS.md` and `LICENSE`.
