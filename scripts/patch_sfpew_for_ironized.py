from pathlib import Path

path = Path("app/build.gradle.kts")
text = path.read_text(encoding="utf-8")

replacements = {
    'displayName = "SFPEW"': 'displayName = "Ironized MobileGlues"',
    'rendererName = "SFPEW"': 'rendererName = "Ironized MobileGlues"',
    'manifestPlaceholders["appLabel"] = "SFPEW"': 'manifestPlaceholders["appLabel"] = "Ironized MobileGlues"',
}
for old, new in replacements.items():
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one occurrence of {old!r}, got {count}")
    text = text.replace(old, new)

legacy_env = 'put("LIBGL_ES", "3")'
count = text.count(legacy_env)
if count != 2:
    raise SystemExit(f"Expected two legacy LIBGL_ES entries (boatEnv + pojavEnv), got {count}")
text = text.replace(legacy_env, legacy_env + '\n                put("SFPEW_EGL", "libmobileglues.so")')

path.write_text(text, encoding="utf-8")
print("Patched legacy FCL/Zalith V1 env to select bundled MobileGlues backend.")
