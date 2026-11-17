// nova_de 主界面 —— 纯 QML 声明式 UI
//
// 约定：
// * Python 通过 context property `backend` 暴露 Property 做双向绑定；
// * 不对分组属性（如 border.color、font.pixelSize）使用 Behavior，
//   需要过渡时改用 states + transitions；
// * delegate 宽度不直接依赖 parent.width，避免绑定循环。

import QtQuick
import QtQuick.Window
import QtQuick.Controls

Window {
    id: root

    visible: true
    width: 900
    height: 560
    color: "#0e1116"
    title: backend.title

    // ----------------------------------------------------------------
    // 暗黑背景层（独立图层，便于后续叠加渐变/阴影）
    // ----------------------------------------------------------------
    Rectangle {
        id: background
        anchors.fill: parent
        color: "#0e1116"

        Rectangle {
            anchors.fill: parent
            gradient: Gradient {
                GradientStop { position: 0.0; color: "#141920" }
                GradientStop { position: 1.0; color: "#0a0d12" }
            }
        }
    }

    // ----------------------------------------------------------------
    // 欢迎文本
    // ----------------------------------------------------------------
    Text {
        id: greetingText
        anchors.centerIn: parent
        text: backend.greeting
        color: "#e6edf3"

        // 分组属性 font.* 不使用 Behavior —— 用 states + transitions 做过渡
        font.pixelSize: 40
        font.bold: true
        horizontalAlignment: Text.AlignHCenter

        states: [
            State {
                name: "compact"
                PropertyChanges { target: greetingText; font.pixelSize: 28 }
            },
            State {
                name: "default"
                PropertyChanges { target: greetingText; font.pixelSize: 40 }
            }
        ]

        transitions: Transition {
            from: "*"
            to: "*"
            NumberAnimation {
                target: greetingText
                property: "font.pixelSize"
                duration: 220
                easing.type: Easing.OutCubic
            }
        }

        // 入场动画：使用 opacity 独立属性，安全无副作用
        opacity: 0
        Component.onCompleted: opacity = 1
        Behavior on opacity {
            NumberAnimation { duration: 600; easing.type: Easing.OutCubic }
        }
    }

    // ----------------------------------------------------------------
    // 退出按钮
    // ----------------------------------------------------------------
    Button {
        id: quitButton
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.bottom: parent.bottom
        anchors.bottomMargin: 32
        text: qsTr("Quit")
        onClicked: backend.requestQuit()
    }
}
