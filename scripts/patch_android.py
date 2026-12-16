import os, shutil
base = 'android/app/src/main'
pkg_dir = os.path.join(base, 'java', 'io', 'github', 'iojh2021', 'freqgen')
os.makedirs(pkg_dir, exist_ok=True)
for f in ('BgPlugin.java', 'AudioService.java', 'MainActivity.java'):
    shutil.copy(os.path.join('native', f), os.path.join(pkg_dir, f))
mp = os.path.join(base, 'AndroidManifest.xml')
m = open(mp, encoding='utf-8').read()
if 'FOREGROUND_SERVICE_MEDIA_PLAYBACK' not in m:
    perms = ('<uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>\n'
             '    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_MEDIA_PLAYBACK"/>\n'
             '    <uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>\n'
             '    <uses-permission android:name="android.permission.WAKE_LOCK"/>\n    ')
    m = m.replace('<application', perms + '<application', 1)
    svc = '<service android:name=".AudioService" android:foregroundServiceType="mediaPlayback" android:exported="false"/>\n    </application>'
    m = m.replace('</application>', svc, 1)
    open(mp, 'w', encoding='utf-8').write(m)
print('patched', pkg_dir)
