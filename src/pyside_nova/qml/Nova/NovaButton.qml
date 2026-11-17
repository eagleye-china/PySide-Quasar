import QtQuick
import QtQuick.Controls.Basic
import Nova 1.0

/*!
    NovaButton - 对齐 pyside-quasar 属性契约的基础按钮。

    属性契约：
      - text      : string   按钮文本
      - variant   : string   "filled" | "outlined" | "flat"
      - color     : string   主题色名（primary/secondary/...）或 #RRGGBB
      - size      : string   "xs" | "sm" | "md" | "lg" | "xl"
      - dense     : bool     紧凑模式
      - rounded   : bool     圆角
      - loading   : bool     加载态（转圈动画）
      - label     : alias    内部文本，允许外部定制

    实现约束：
      - 不使用 `Behavior on xxx` 等分组属性动画；
      - hover / press / variant 变化统一由 states + transitions 驱动。
*/
AbstractButton {
    id: control

    // ---- 公共属性 ----
    property string variant: "filled"
    property string color: "primary"
    property string size: "md"
    property bool dense: false
    property bool rounded: true
    property alias label: labelItem

    // ---- 派生状态（供 states 使用）----
    readonly property bool isFilled: variant === "filled"
    readonly property bool isOutlined: variant === "outlined"
    readonly property bool isFlat: variant === "flat"

    // ---- 主题色解析 ----
    readonly property color themeColor: Theme.color(color)

    // ---- 尺寸令牌 ----
    readonly property real tokenHeight: {
        switch (size) {
        case "xs":
            return 24 * Theme.dp;
        case "sm":
            return 30 * Theme.dp;
        case "lg":
            return 46 * Theme.dp;
        case "xl":
            return 54 * Theme.dp;
        default:
            return 36 * Theme.dp;
        }
    }

    readonly property real tokenPadding: dense ? 8 * Theme.dp : 16 * Theme.dp

    readonly property real tokenFontSize: {
        switch (size) {
        case "xs":
            return 11 * Theme.dp;
        case "sm":
            return 12 * Theme.dp;
        case "lg":
            return 15 * Theme.dp;
        case "xl":
            return 17 * Theme.dp;
        default:
            return 13 * Theme.dp;
        }
    }

    // ---- 交互反馈强度：0 = 常态，1 = 按下 ----
    readonly property real interactionLevel: !enabled ? 0 : (down ? 1.0 : (hovered ? 0.5 : 0.0))

    // ---- 前景色 ----
    readonly property color foregroundColor: isFilled ? Theme.foreground : themeColor

    // ---- 背景 / 边框：由 states 驱动 ----
    property color backgroundColor: themeColor
    property color borderLineColor: "transparent"

    // loading 时阻断交互，但保留外观
    enabled: !loading

    implicitHeight: tokenHeight
    implicitWidth: labelRow.implicitWidth + tokenPadding * 2
    horizontalPadding: tokenPadding
    verticalPadding: 0
    focusPolicy: Qt.TabFocus

    contentItem: Item {
        implicitWidth: labelRow.implicitWidth
        implicitHeight: labelRow.implicitHeight

        Row {
            id: labelRow
            anchors.centerIn: parent
            spacing: 6 * Theme.dp

            // ---- loading 转圈 ----
            Item {
                id: spinner
                width: control.tokenFontSize * 1.4
                height: width
                anchors.verticalCenter: parent.verticalCenter
                visible: control.loading
                opacity: control.loading ? 1.0 : 0.0

                RotationAnimation on rotation {
                    from: 0
                    to: 360
                    duration: 900
                    loops: Animation.Infinite
                    running: control.loading
                }

                Canvas {
                    anchors.fill: parent
                    onPaint: {
                        var ctx = getContext("2d");
                        ctx.reset();
                        var r = width / 2;
                        var lineWidth = Math.max(1.5, r * 0.22);
                        ctx.lineWidth = lineWidth;
                        ctx.lineCap = "round";
                        ctx.strokeStyle = control.foregroundColor;
                        ctx.globalAlpha = 0.25;
                        ctx.beginPath();
                        ctx.arc(r, r, r - lineWidth, 0, Math.PI * 2);
                        ctx.stroke();
                        ctx.globalAlpha = 1.0;
                        ctx.beginPath();
                        ctx.arc(r, r, r - lineWidth, 0, Math.PI * 0.75);
                        ctx.stroke();
                    }
                    onWidthChanged: requestPaint()
                    onHeightChanged: requestPaint()
                }
            }

            Text {
                id: labelItem
                text: control.text
                color: control.foregroundColor
                font.pixelSize: control.tokenFontSize
                font.bold: control.isFilled
                horizontalAlignment: Text.AlignHCenter
                verticalAlignment: Text.AlignVCenter
                elide: Text.ElideRight
            }
        }
    }

    background: Rectangle {
        radius: control.rounded ? height / 2 : 0
        color: control.backgroundColor
        border.width: control.isOutlined ? Math.max(1, 1 * Theme.dp) : 0
        border.color: control.borderLineColor
        opacity: control.enabled ? 1.0 : 0.45
    }

    // ---- 状态机：variant 与交互态联合驱动颜色 ----
    states: [
        State {
            name: "filled"
            when: control.isFilled
            PropertyChanges {
                target: control
                backgroundColor: Qt.rgba(control.themeColor.r, control.themeColor.g, control.themeColor.b, 1.0 - control.interactionLevel * 0.18)
                borderLineColor: "transparent"
            }
        },
        State {
            name: "outlined"
            when: control.isOutlined
            PropertyChanges {
                target: control
                backgroundColor: Qt.rgba(control.themeColor.r, control.themeColor.g, control.themeColor.b, control.interactionLevel * 0.14)
                borderLineColor: Qt.rgba(control.themeColor.r, control.themeColor.g, control.themeColor.b, control.interactionLevel > 0 ? 1.0 : 0.7)
            }
        },
        State {
            name: "flat"
            when: control.isFlat
            PropertyChanges {
                target: control
                backgroundColor: Qt.rgba(control.themeColor.r, control.themeColor.g, control.themeColor.b, control.interactionLevel * 0.14)
                borderLineColor: "transparent"
            }
        }
    ]

    transitions: [
        Transition {
            to: "*"
            ColorAnimation {
                target: control
                property: "backgroundColor"
                duration: 160
                easing.type: Easing.OutCubic
            }
        },
        Transition {
            to: "*"
            ColorAnimation {
                target: control
                property: "borderLineColor"
                duration: 160
                easing.type: Easing.OutCubic
            }
        }
    ]
}
