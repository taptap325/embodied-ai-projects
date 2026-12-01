# 机器人具身智能开源项目

最近同步于 2026-12-02（北京时间），共收录 16 个项目。仓库通过 Git 子模块保存上游项目的具体版本。

| 方向 | 上游项目 | 许可证 | 收录版本 |
| --- | --- | --- | --- |
| 具身智能 | [AmirRoshankar/DeskBuddy](https://github.com/AmirRoshankar/DeskBuddy) | Apache-2.0 | [`49939bac`](https://github.com/AmirRoshankar/DeskBuddy/commit/49939bacc9fb8e3f2f5dbada9c906735bb59caad) |
| 具身智能 | [GrinZero/super-looi](https://github.com/GrinZero/super-looi) | GPL-3.0 | [`6ac7f9ba`](https://github.com/GrinZero/super-looi/commit/6ac7f9ba1215131707958f5ef411dcadfacfc14f) |
| 具身智能 | [limxdynamics/limxdynamics](https://github.com/limxdynamics/limxdynamics) | Apache-2.0 | [`6a1bb0f4`](https://github.com/limxdynamics/limxdynamics/commit/6a1bb0f46766c84c2068e5a1d35b9d8cd694e2e9) |
| 具身智能 | [tanbopiao/constraint-runtime](https://github.com/tanbopiao/constraint-runtime) | AGPL-3.0 | [`12df83d5`](https://github.com/tanbopiao/constraint-runtime/commit/12df83d55bc32f02c2c51363ecaa569afa9b5da7) |
| 机器人学习 | [D-Robotics/robot-learning-platform](https://github.com/D-Robotics/robot-learning-platform) | Apache-2.0 | [`3089e68e`](https://github.com/D-Robotics/robot-learning-platform/commit/3089e68e2a9e46d008440eabca2ace8b7a495619) |
| 机器人学习 | [FrederikHasecke/paraflex-gripper](https://github.com/FrederikHasecke/paraflex-gripper) | Apache-2.0 | [`1ab50db7`](https://github.com/FrederikHasecke/paraflex-gripper/commit/1ab50db74763c2b00b6c58332df1f78316a91136) |
| 机器人学习 | [nvtoan0201-swe/ai-table-tennis-robot](https://github.com/nvtoan0201-swe/ai-table-tennis-robot) | MIT | [`1cdac494`](https://github.com/nvtoan0201-swe/ai-table-tennis-robot/commit/1cdac494319d8ff4768d3976b08f6502720a7a17) |
| 机器人学习 | [waltstephen/CaPtain](https://github.com/waltstephen/CaPtain) | MIT | [`8e581c89`](https://github.com/waltstephen/CaPtain/commit/8e581c89303cd0313cda734cff4b52155960df93) |
| 机器人操作 | [Daeda1used/GraspPanda](https://github.com/Daeda1used/GraspPanda) | Apache-2.0 | [`538538dc`](https://github.com/Daeda1used/GraspPanda/commit/538538dcf32974de039df8c1d82467b0060e1a51) |
| 机器人操作 | [Garfield-kh/TinyAstral](https://github.com/Garfield-kh/TinyAstral) | Apache-2.0 | [`131d2a90`](https://github.com/Garfield-kh/TinyAstral/commit/131d2a902a0c14088508e557fa3c4be443de5af2) |
| 机器人操作 | [mani-skill/ManiSkill](https://github.com/mani-skill/ManiSkill) | Apache-2.0 | [`62ff3a58`](https://github.com/mani-skill/ManiSkill/commit/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3) |
| 机器人操作 | [radwamuhammad47/FactorDP](https://github.com/radwamuhammad47/FactorDP) | MIT | [`65fce6c8`](https://github.com/radwamuhammad47/FactorDP/commit/65fce6c8e3590f71d68e82ced230dcd74b115929) |
| 机器人操作 | [simpler-env/SimplerEnv](https://github.com/simpler-env/SimplerEnv) | MIT | [`eddb5690`](https://github.com/simpler-env/SimplerEnv/commit/eddb5690749a1e34267807c0f7b5eede323918d7) |
| 视觉导航 | [atlasmarkz/microduck-qwen](https://github.com/atlasmarkz/microduck-qwen) | Apache-2.0 | [`3b61653d`](https://github.com/atlasmarkz/microduck-qwen/commit/3b61653d2a609ecf5dd54f27728064379f9aeb38) |
| 视觉导航 | [devendrachaplot/Neural-SLAM](https://github.com/devendrachaplot/Neural-SLAM) | MIT | [`8876e1ea`](https://github.com/devendrachaplot/Neural-SLAM/commit/8876e1eafff5414e92d72347d89488d970a4f6b2) |
| 视觉导航 | [Sage-PhysicalAI/InternNav](https://github.com/Sage-PhysicalAI/InternNav) | MIT | [`7a5c6240`](https://github.com/Sage-PhysicalAI/InternNav/commit/7a5c62400ac45b313d9b709c740b64191556a242) |

## 获取源码

克隆时运行 `git clone --recurse-submodules <本仓库地址>`。更新本地副本时，先运行 `git pull`，再运行 `git submodule update --init --recursive`。

## 同步规则

GitHub Actions 每天在北京时间 09:17 检查，距上次成功同步满两个日历日时执行。可以在 Actions 页手动运行。每次更新已收录项目的版本，并最多新增四个项目。首次按星标数发现项目，后续按最近活动发现，范围为上述方向中标注了受支持开源许可证的公开仓库。上游归档、转为私有、删除或许可证无法识别时，保留上次收录记录。
