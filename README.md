# 机器人具身智能开源项目

最近同步于 2026-11-30（北京时间），共收录 12 个项目。仓库通过 Git 子模块保存上游项目的具体版本。

| 方向 | 上游项目 | 许可证 | 收录版本 |
| --- | --- | --- | --- |
| 具身智能 | [AmirRoshankar/DeskBuddy](https://github.com/AmirRoshankar/DeskBuddy) | Apache-2.0 | [`01b756ce`](https://github.com/AmirRoshankar/DeskBuddy/commit/01b756cee597a8c8d912f17727c936a586cfc4f9) |
| 具身智能 | [tanbopiao/constraint-runtime](https://github.com/tanbopiao/constraint-runtime) | Apache-2.0 | [`406eae98`](https://github.com/tanbopiao/constraint-runtime/commit/406eae98dc481dc55352f0b4a4fdc8ece8304522) |
| 机器人学习 | [D-Robotics/robot-learning-platform](https://github.com/D-Robotics/robot-learning-platform) | Apache-2.0 | [`d53f9059`](https://github.com/D-Robotics/robot-learning-platform/commit/d53f9059d14a49815c34df70c6ad1419bb06a7ff) |
| 机器人学习 | [FrederikHasecke/paraflex-gripper](https://github.com/FrederikHasecke/paraflex-gripper) | Apache-2.0 | [`3114a822`](https://github.com/FrederikHasecke/paraflex-gripper/commit/3114a822011891da6e638c0a5554e18f3aabd296) |
| 机器人学习 | [nvtoan0201-swe/ai-table-tennis-robot](https://github.com/nvtoan0201-swe/ai-table-tennis-robot) | MIT | [`1cdac494`](https://github.com/nvtoan0201-swe/ai-table-tennis-robot/commit/1cdac494319d8ff4768d3976b08f6502720a7a17) |
| 机器人操作 | [Garfield-kh/TinyAstral](https://github.com/Garfield-kh/TinyAstral) | Apache-2.0 | [`131d2a90`](https://github.com/Garfield-kh/TinyAstral/commit/131d2a902a0c14088508e557fa3c4be443de5af2) |
| 机器人操作 | [mani-skill/ManiSkill](https://github.com/mani-skill/ManiSkill) | Apache-2.0 | [`62ff3a58`](https://github.com/mani-skill/ManiSkill/commit/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3) |
| 机器人操作 | [radwamuhammad47/FactorDP](https://github.com/radwamuhammad47/FactorDP) | MIT | [`2801221a`](https://github.com/radwamuhammad47/FactorDP/commit/2801221aa0222019fc6bc823e22e38f4f9ec7f7f) |
| 机器人操作 | [simpler-env/SimplerEnv](https://github.com/simpler-env/SimplerEnv) | MIT | [`eddb5690`](https://github.com/simpler-env/SimplerEnv/commit/eddb5690749a1e34267807c0f7b5eede323918d7) |
| 视觉导航 | [atlasmarkz/microduck-qwen](https://github.com/atlasmarkz/microduck-qwen) | Apache-2.0 | [`3b61653d`](https://github.com/atlasmarkz/microduck-qwen/commit/3b61653d2a609ecf5dd54f27728064379f9aeb38) |
| 视觉导航 | [devendrachaplot/Neural-SLAM](https://github.com/devendrachaplot/Neural-SLAM) | MIT | [`8876e1ea`](https://github.com/devendrachaplot/Neural-SLAM/commit/8876e1eafff5414e92d72347d89488d970a4f6b2) |
| 视觉导航 | [Sage-PhysicalAI/InternNav](https://github.com/Sage-PhysicalAI/InternNav) | MIT | [`7a5c6240`](https://github.com/Sage-PhysicalAI/InternNav/commit/7a5c62400ac45b313d9b709c740b64191556a242) |

## 获取源码

克隆时运行 `git clone --recurse-submodules <本仓库地址>`。更新本地副本时，先运行 `git pull`，再运行 `git submodule update --init --recursive`。

## 同步规则

GitHub Actions 每天在北京时间 09:17 检查，距上次成功同步满两个日历日时执行。可以在 Actions 页手动运行。每次更新已收录项目的版本，并最多新增四个项目。首次按星标数发现项目，后续按最近活动发现，范围为上述方向中标注了受支持开源许可证的公开仓库。上游归档、转为私有、删除或许可证无法识别时，保留上次收录记录。
