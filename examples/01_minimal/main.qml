import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import Nova 1.0

/*!
    01_minimal - NovaButton 冒烟测试页面
    - 覆盖 variant: filled / outlined / flat
    - 覆盖 color 主题色映射
    - 覆盖 size / dense / rounded
    - 覆盖 loading 转圈与 hover 过渡
*/
ApplicationWindow {
    id: window
    width: 960
    height: 640
    visible: true
    title: qsTr("PySide-Nova · Minimal Button Example")
    color: Theme.background

    // 供所有按钮共用：点击后回显到页脚
    function echoClick(label) {
        echo.text = qsTr("Clicked: ") + label
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 32 * Theme.dp
        spacing: 24 * Theme.dp

        Text {
            text: qsTr("NovaButton")
            color: Theme.textPrimary
            font.pixelSize: 22 * Theme.dp
            font.bold: true
        }

        // ---- variant 对比 ----
        Text {
            text: qsTr("Variants")
            color: Theme.grey
            font.pixelSize: 13 * Theme.dp
        }

        RowLayout {
            spacing: 12 * Theme.dp

            NovaButton {
                text: qsTr("Filled"); variant: "filled"; color: "primary"
                onClicked: window.echoClick(text)
            }
            NovaButton {
                text: qsTr("Outlined"); variant: "outlined"; color: "primary"
                onClicked: window.echoClick(text)
            }
            NovaButton {
                text: qsTr("Flat"); variant: "flat"; color: "primary"
                onClicked: window.echoClick(text)
            }
        }

        // ---- color 主题色映射 ----
        Text {
            text: qsTr("Colors")
            color: Theme.grey
            font.pixelSize: 13 * Theme.dp
        }

        RowLayout {
            spacing: 12 * Theme.dp

            NovaButton { text: qsTr("Primary"); color: "primary"; onClicked: window.echoClick(text) }
            NovaButton { text: qsTr("Secondary"); color: "secondary"; onClicked: window.echoClick(text) }
            NovaButton { text: qsTr("Positive"); color: "positive"; onClicked: window.echoClick(text) }
            NovaButton { text: qsTr("Negative"); color: "negative"; onClicked: window.echoClick(text) }
            NovaButton { text: qsTr("Warning"); color: "warning"; onClicked: window.echoClick(text) }
            NovaButton { text: qsTr("#7E57C2"); color: "#7E57C2"; onClicked: window.echoClick(text) }
        }

        // ---- size / dense / rounded ----
        Text {
            text: qsTr("Sizes & Shapes")
            color: Theme.grey
            font.pixelSize: 13 * Theme.dp
        }

        RowLayout {
            spacing: 12 * Theme.dp

            NovaButton { text: qsTr("xs"); size: "xs"; onClicked: window.echoClick(text) }
            NovaButton { text: qsTr("sm"); size: "sm"; onClicked: window.echoClick(text) }
            NovaButton { text: qsTr("md"); size: "md"; onClicked: window.echoClick(text) }
            NovaButton { text: qsTr("lg"); size: "lg"; onClicked: window.echoClick(text) }
            NovaButton { text: qsTr("xl"); size: "xl"; onClicked: window.echoClick(text) }
            NovaButton { text: qsTr("dense"); dense: true; onClicked: window.echoClick(text) }
            NovaButton { text: qsTr("square"); rounded: false; onClicked: window.echoClick(text) }
        }

        // ---- loading 状态：点击后进入转圈，1.5s 后恢复 ----
        Text {
            text: qsTr("Loading")
            color: Theme.grey
            font.pixelSize: 13 * Theme.dp
        }

        RowLayout {
            spacing: 12 * Theme.dp

            NovaButton {
                id: asyncBtn
                text: asyncBtn.loading ? qsTr("Loading...") : qsTr("Click to load")
                loading: false
                color: "positive"

                Timer {
                    id: doneTimer
                    interval: 1500
                    repeat: false
                    onTriggered: asyncBtn.loading = false
                }

                onClicked: {
                    asyncBtn.loading = true
                    doneTimer.restart()
                }
            }

            NovaButton {
                text: qsTr("Outlined loading")
                variant: "outlined"
                color: "secondary"
                loading: true
            }
        }

        // ---- 交互回显 ----
        Text {
            id: echo
            text: qsTr("Click any button...")
            color: Theme.textPrimary
            font.pixelSize: 14 * Theme.dp
        }

        Item { Layout.fillHeight: true }
    }
}
