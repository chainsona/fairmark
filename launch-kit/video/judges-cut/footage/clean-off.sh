export ANDROID_SERIAL=SM02E4060322950
adb shell am broadcast -a com.android.systemui.demo -e command exit >/dev/null
adb shell settings put global sysui_demo_allowed 0
adb shell cmd notification set_dnd off
echo "restored zen=$(adb shell settings get global zen_mode) demo=$(adb shell settings get global sysui_demo_allowed)"
