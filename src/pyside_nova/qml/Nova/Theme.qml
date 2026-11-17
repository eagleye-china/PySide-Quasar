pragma Singleton
import QtQuick

/*!
    Nova 主题单例：集中管理调色板与逻辑像素缩放。
    所有组件只能从这里取色，禁止硬编码颜色。
*/
QtObject {
    id: theme

    // ---- 逻辑像素缩放 ----
    readonly property real dp: 1.0

    // ---- 品牌色板（对齐 Quasar 命名） ----
    readonly property color primary: "#1976D2"
    readonly property color secondary: "#26A69A"
    readonly property color accent: "#9C27B0"
    readonly property color positive: "#21BA45"
    readonly property color negative: "#C10015"
    readonly property color info: "#31CCEC"
    readonly property color warning: "#F2C037"
    readonly property color dark: "#1D1D1D"
    readonly property color grey: "#9E9E9E"

    // ---- 语义色 ----
    readonly property color foreground: "#FFFFFF"
    readonly property color background: "#121212"
    readonly property color surface: "#1E1E1E"
    readonly property color textPrimary: "#E0E0E0"

    // ---- 工具函数：按名称取色 ----
    function color(name) {
        if (!name)
            return primary
        if (name.charAt(0) === "#")
            return name
        var c = theme[name]
        return (c !== undefined && c !== null) ? c : primary
    }
}
