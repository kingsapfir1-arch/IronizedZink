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

# Give the Ironized MobileGlues renderer its own public version label.
# Keep upstream versionCode mechanics unchanged; only the displayed versionName changes.
old_version = 'versionName = "%d.%02d.%s".format(sfpewMajor, sfpewMinor, gitShortHash)'
if text.count(old_version) != 1:
    raise SystemExit("Could not find the expected upstream versionName expression exactly once")
text = text.replace(old_version, 'versionName = "26.13"')

path.write_text(text, encoding="utf-8")
print("Configured MobileGlues as the default backend for V2 and legacy FCL renderer metadata.")

# Profile UI and Mali color-path test are applied by the build workflow.
# Rebuild after correcting the loader patch sequence.
