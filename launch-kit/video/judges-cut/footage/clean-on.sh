export ANDROID_SERIAL=SM02E4060322950
adb shell cmd statusbar collapse
adb shell cmd notification set_dnd on
adb shell settings put global sysui_demo_allowed 1
for c in "command enter" "command clock -e hhmm 0941" "command battery -e level 100 -e plugged false" "command network -e wifi show -e level 4 -e fully true" "command network -e mobile show -e datatype none -e level 4 -e fully true" "command notifications -e visible false" "command status -e bluetooth hide -e volume hide -e alarm hide -e location hide"; do adb shell am broadcast -a com.android.systemui.demo -e $c >/dev/null; done
