const fs = require('fs');
const f = 'android/app/src/main/AndroidManifest.xml';
const add = '<uses-permission android:name="android.permission.CAMERA"/>\n<uses-feature android:name="android.hardware.camera" android:required="false"/>\n';
fs.writeFileSync(f, fs.readFileSync(f, 'utf8').replace('</manifest>', add + '</manifest>'));
fs.rmSync('android/app/src/main/res/mipmap-anydpi-v26', { recursive: true, force: true });
