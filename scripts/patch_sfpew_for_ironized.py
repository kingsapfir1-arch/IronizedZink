from pathlib import Path

path = Path("app/build.gradle.kts")
text = path.read_text(encoding="utf-8")

replacements = {
    'displayName = "SFPEW"': ('displayName = "Ironized MobileGlues"', 2),
    'rendererName = "SFPEW"': ('rendererName = "Ironized MobileGlues"', 1),
    'manifestPlaceholders["appLabel"] = "SFPEW"': ('manifestPlaceholders["appLabel"] = "Ironized MobileGlues"', 1),
    'val systemBackend = "libEGL.so"': ('val defaultBackend = if (hasMobileGlues) "libmobileglues.so" else "libEGL.so"', 1),
    'items = RendererConfig.EnvItems(systemBackend, bundledBackends),': ('items = RendererConfig.EnvItems(defaultBackend, (listOf("libEGL.so") + bundledBackends).distinct().filterNot { it == defaultBackend }),', 1),
}
for old, (new, expected) in replacements.items():
    count = text.count(old)
    if count != expected:
        raise SystemExit(f"Expected {expected} occurrence(s) of {old!r}, got {count}")
    text = text.replace(old, new)

legacy_env = 'put("LIBGL_ES", "3")'
count = text.count(legacy_env)
if count != 2:
    raise SystemExit(f"Expected two legacy LIBGL_ES entries (boatEnv + pojavEnv), got {count}")
text = text.replace(legacy_env, legacy_env + '\n                put("SFPEW_EGL", "libmobileglues.so")')

path.write_text(text, encoding="utf-8")
print("Configured MobileGlues as the default backend for V2 and legacy FCL renderer metadata.")
