[app]
title = EMRAN
package.name = emran
package.domain = app.emran
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,json
version = 1.0
requirements = python3,kivy,arabic-reshaper,python-bidi
p4a.branch = develop
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/assets/icon.png
presplash.filename = %(source.dir)s/assets/presplash.png
android.permissions = INTERNET
android.api = 33
android.minapi = 24
android.ndk = 28c
android.archs = arm64-v8a
android.accept_sdk_license = True
android.skip_update = True
[buildozer]
log_level = 2
warn_on_root = 1
