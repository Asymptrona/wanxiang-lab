![万象实验室应用图标](assets/icon.png)

# 万象实验室 · Pantheon Lab 桌面版

《万象实验室》单文件科学实验与公式知识库的 Windows 桌面封装。

## 功能与内容

- 数学、物理、化学、生物四大学科知识体系
- 9 部主字典共 6513 条：符号 1071、公式 1202、定理 821、定义 663、化学方程式 1186、几何模型 386、猜想与前沿 466、常数 598、前沿增补 120
- 2 个辅助索引：跨学科冲突区 50 条、易混淆概念对 107 条
- 公式变量与符号字典双向关联：3877 个变量实例全部可解析
- 6 个 GeoGebra 原版套件、3 座真理沙盒、184 个实验台、22 组网络实验模组
- 专题页《如果把化学一直学下去……》
- 技能「镇魔塔 · 单人闯关」：九层试炼，覆盖数学 / 物理 / 化学 / 生物 / 跨学科，答对解锁下一层，进度自动保存在本机
- 技能「留言板」：填写称呼、分类与留言，一键通过 GitHub Issue 发送给作者，并在应用内公开展示公开留言
- 单文件自包含，主界面、字典与推导动画离线可用

## 安装

从 Releases 下载：

- `WanxiangLab-Setup-1.0.0-x64.exe`：安装版，可选安装目录并创建快捷方式
- `WanxiangLab-Portable-1.0.0-x64.exe`：便携版，免安装

系统要求：Windows 10/11 x64。当前构建未购买代码签名证书，首次运行 Windows 可能显示“未知发布者”，请选择“更多信息 → 仍要运行”。

## 本地开发

```powershell
npm install
$env:ELECTRON_MIRROR = "https://npmmirror.com/mirrors/electron/"
npm start
```

## 构建安装包

```powershell
$env:ELECTRON_MIRROR = "https://npmmirror.com/mirrors/electron/"
$env:ELECTRON_BUILDER_BINARIES_MIRROR = "https://npmmirror.com/mirrors/electron-builder-binaries/"
npm run dist
```

产物位于 `dist/`。
