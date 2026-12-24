# P3 去 lab 操作清单

## 已完成的准备

- 已下载官方 p3 代码及三个输入/参考 ZIP，三个 ZIP 的 CRC 校验通过。
- 已完成 exercises.py 的两个函数，课程提供的两个检查均通过。
- 已验证配对基础模型的 590 道题、4,720 条回答，pass@1/4/8 与官方 seed 42 汇总一致。
- reference_baseline.json 只包含训练前的真实参考结果；不是完整 analysis.json。
- REPORT_OUTLINE.md 是报告提纲，所有训练后结论必须用自己实验的数据填写。

预约、账号、lab 开放时间需要按 Blackboard/助教的通知安排；本清单没有替你预约。
GPU 任务预计约 2 小时 20 分钟，建议留至少 3 小时，并准备可用的文件传输方式。

## 出发前带什么

带走本地 p3/prelab/prelab-pack.zip（这是准备包，不是提交包）。
包内 exercises.py 是已完成版本；其余是本清单、报告提纲和训练前参考汇总。
不需要把 Mac 的 .venv 或整个项目环境复制到工作站。

## 到 lab 后

1. 在分配给你的工作站上，用 VS Code 打开课程预配置的 ~/work/project3。
   使用工作站已有的 Project 3，不要用本地整个 p3 目录覆盖它，尤其是 .project3。
2. 将准备包解压到单独的临时文件夹，仅把其中的 exercises.py 复制到 ~/work/project3/。
3. 新建终端，确认位置和课程环境：

```bash
cd ~/work/project3
pwd
ls -ld .project3
python3 check_analysis.py
```

检查应显示 Ran 2 tests / OK。.project3 应存在；若课程环境缺失，找助教。
若 booking-run 已存在，先确认是不是本组已有结果，不要删除或直接重复运行。

4. 按课程默认配置启动一次完整任务：

```bash
bash run.sh
```

保持终端和登录会话，不要让机器休眠或重启。
该命令使用课程准备好的环境、模型及基础模型参考结果，训练 128 道题一轮，
每题 4 条训练 rollout，再对 590 道评测题各生成 8 条回答。
不要为了赶时间修改训练器、评估器、检查、采样数或训练参数。

5. 等脚本正常完成，确认关键输出：

```bash
ls -lh booking-run/part3-analysis.zip
ls -lh booking-run/train/export/lora_adapter/
cat booking-run/train/training.json
python3 analyze.py booking-run > analysis.json
```

完整课堂任务通常有 final_step=128、rollouts_per_group=4。
分析应包含 math500 的 500 题、aime 的 90 题，以及每题 8 次采样。
若训练或评估报错，保存终端最后的错误和 booking-run/train/train.log，
请助教协助；不要反复运行或删除已有结果。

## 离开 lab 前必须备份

将下列材料复制到自己的电脑或可靠的私人存储位置，并确认复制完成：

- booking-run/part3-analysis.zip：最重要，含训练日志、rollout、配对评估与计时。
- booking-run/train/export/lora_adapter/：整个目录单独保留，不放进最终提交包。
- analysis.json：可以后续重算，但建议同时带走。

在目标电脑上验证分析 ZIP 完整性（把路径换成实际文件位置）：

```bash
python3 -m zipfile -t part3-analysis.zip
```

成功后再解压到新的工作文件夹。原始导出 ZIP 保留一份不修改的备份。

## 回到 Mac 后

在解压后的文件夹中确认 exercises.py 是已完成版；若导出包仍是 starter，
用准备包中的版本替换。然后运行：

```bash
python3 check_analysis.py
python3 analyze.py run > analysis.json
```

从 analysis.json 选择案例，再用课程脚本查看实际回答：

```bash
# 1 替换为实际训练 step；这会显示该 step 的训练回答。
python3 inspect_trajectory.py run training 1

# 示例：仅当实际 ID 是 aime24/1 时使用下面这条；draw 为 0 到 7。
python3 inspect_trajectory.py run eval aime24 1 --draw 0
```

根据 REPORT_OUTLINE.md 写报告，记录案例的 step、question ID、benchmark、draw。
不把参考结果当作本组 GRPO 结果，不用五次基线均值替代配对的 original 结果。

## 最终提交检查

- 截止：12 月 27 日 23:59；每组向 Blackboard Part III 提交一次。
- ZIP 名称 part3-analysis.zip，直接打包文件夹的内容，避免多套一层目录。
- 顶层有 report.pdf、analysis.json、完成的 exercises.py、课程三个分析脚本及 run/。
- 保留 run/original/ 和训练日志；纳入报告使用的额外分析脚本。
- 不包含权重、checkpoint、adapter、共享输入 ZIP、prelab-pack.zip。
- 正文最多 2 页，参考文献和附录合计最多另加 2 页；写明组员贡献和困难处理。

依据：p3/README.md、p3/AGENTS.md、p3/deploy/run_classroom.sh 和 P3 handbook。
