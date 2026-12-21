客厅最终交付 · Isaac Sim 5.1 · 直接打开 USDA

1. 完整解压 ZIP，保留 scene 文件夹内的目录结构。
2. 在普通 Isaac Sim 5.1 的 File → Open 中选择解出的 scene/room.usda。如正在看此前的版本，请重新打开更新后的这个文件。
3. 当前工作站默认的 RTX - Real-Time（旧版实时）已经实测。打开时是电视柜机位：看右侧屏幕下方的镜墙，应能看到地面和家具倒影；拉近中央柜门，应能辨认竖纹和下部较亮的玻璃。
4. 在相机菜单选择 lounge_wide 查看全景，console_detail 查看电视柜和镜墙，glass_detail 查看柜门。切换到 display_portrait 可以近看沙发前茶几上的黄绿色薄片，lounge_wide 可从另一方向核对。
5. 一个 USDA 入口即可载入全场。几何、物理层和 PNG 纹理由相对路径引用，请将它们与入口一同保留。操作与查看均可在 Isaac Sim 图形界面完成。

手动操作两扇移门
在视口左上相机菜单选择 Cameras → pocket_door_overview，点击 Play。面向门洞时，画面右扇起初露出约61厘米，左扇约11厘米。按住 Shift 和鼠标左键，抓住黑色正面凹把沿轨道拖动。
• 右扇向画面左侧、左扇向画面右侧拉出，在门洞中线合拢。两扇受独立关节约束。
• 向各自墙边推到止点，两侧都保留约11厘米木面，正面把手完整露在外面。同一机位直接抓这个把手向中间拉回。左扇打开场景时已在回推止点，可先将它向中线拉出再推回。
• Stop 恢复原片中的非对称初态。电视柜右上抽屉可用 drawer_detail 镜头抓圆钮拉出并推回；中央玻璃翻板可用 glass_detail 镜头抓下缘把手抬起、托住、放下。

尺寸与依据
门洞模型净宽1.99462米，门扇向中间的限位在门洞中线，往墙一端的止点参照第三段视频里的左扇。每扇从一个止点到另一个止点的净行程为0.88731米。考虑装配中缝，外止点的实际木面宽约109毫米，黑把约80毫米宽；两扇在中间合上后留约1.8毫米缝。为让门在墙内运行并避开床架，轨道比验收静态版后移约0.19米。
第三段视频里先握右把往中间拉，再转向左侧窄扇握住另一只把手。右扇回放采用30厘米示范位移。走拍能辨认方向与过程，精确米数是建模估计。两扇的机械止点已按用户确认的位置另行实测。

原片、实测与通用工作流
reference/source/ 中是三段原始视频。reference/茶几薄片原片与实测对照.jpg 可核对茶几上的黄绿色薄片及外缘。reference/镜墙与柜门实测对照.jpg 并排展示原片、旧版直接打开结果及本次修正，在 validation/镜墙与柜门局部读数.json 可核对取样。本次保留四块原镜板全部倒角，把银面与透明倒角分开渲染；柜内补光近似从正面进入的室内光。历史总览 reference/原片与实时场景对照.png 与 validation/原片对照索引.json 对应此前在 RTX Real-Time 2.0 下拍摄的五组静帧。
reference/door-comparison.mp4、door-comparison.jpg、visible-stop-source.jpg 和 front-handles-at-stops.jpg 是上次通过的物理动作与把手端点对照，保留当时的渲染标定。
validation/source-frames.jsonl.gz、operation.jsonl.gz 是相同物理层在此前版本中 120 Hz 试验的动作与受力记录，validation/physics.json 记录边界、止点与测试结果。
场景资源使用包内相对路径。OmniGlass 与 OmniSurface 来自 Isaac Sim 5.1 随附的 MDL 材质库。
