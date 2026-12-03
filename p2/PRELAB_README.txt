P2 实验室操作清单
=================

已完成的本地准备
- analysis_exercises.py 的两个 TODO 已实现。
- python3 check_analysis.py 已通过；测试、训练、评测和数据文件未修改。
- 本准备包不是最终作业，不含训练结果或报告。

去实验室前
1. 按课程安排预约工作站，预留一次完整时段。
   README 估计完整流程约 1.5–2 小时；4.5 小时预约可留出排错和备份时间。
2. 将 p2-prelab.zip 带到工作站（例如通过 U 盘或自己的文件传输方式）。
3. 确保能将结果带回个人电脑；LoRA adapters 需要另行备份，导出分析包不含它们。

到实验室：安装完成的分析代码
1. 在 VS Code 打开学校已配置好的 ~/work/project2，打开终端：

   cd ~/work/project2
   pwd

2. 解压 p2-prelab.zip 到一个临时文件夹。
   先将工作站现有的 analysis_exercises.py 复制一份到自己的备份位置，
   再将准备包中的 analysis_exercises.py 复制到 ~/work/project2/。
   不需要替换工作站的其他课程文件或重新安装环境。

3. 检查代码：

   python3 check_analysis.py

   预期输出：Both analysis checks passed.
   如果工作站上的测试与本地版本不同，先检查版本差异，不要改测试。

到实验室：训练与评测
1. 检查 GPU、环境和已有运行目录：

   nvidia-smi
   ls -ld .project2 booking-run
   printenv P2_STUDENT P2_TEACHER P2_SFT_PYTHON P2_OPD_PYTHON P2_EVAL_PYTHON

   上述 ls 中 booking-run 不存在属于正常情况。
   学校配置可能通过 .project2 符号链接提供环境，也可能已设置 P2_* 变量。
   run.sh 会检查所需变量和 GPU 是否空闲。
   如有已有的 booking-run，先确认归属并保留，不能直接删除或覆盖。
   如提示 GPU 忙或模型/环境未配置，联系现场助教检查分配的工作站。

2. 在项目目录按默认设置运行一次：

   bash run.sh

   等待终端显示 Report ready after ... seconds，并确认命令成功退出。
   过程中保持工作站会话运行。发生错误时记录完整报错，保留已有输出。
   不要直接重复运行或删除失败目录；run.sh 不支持从已有目录自动续跑。

3. 运行分析：

   python3 check_analysis.py
   python3 analyze_results.py booking-run/scores > analysis.json
   python3 -m json.tool analysis.json > /dev/null
   cat booking-run/scores/summary.csv

   仅在分析命令成功、JSON 可解析时将 analysis.json 作为有效结果。

4. 导出便携分析包：

   python3 export_analysis.py
   python3 -m zipfile -t part2-analysis.zip

   导出脚本会检查必需文件是否存在；不要用不完整输出代替成功导出。
   若 ZIP 已存在，保留它并使用新的文件名，例如：

   python3 export_analysis.py --output part2-analysis-backup.zip

离开实验室前必须备份
- part2-analysis.zip：包含分析代码、训练题、OPD rollouts、训练摘要、
  timing 日志和八个评分文件，可回个人电脑继续分析。
- analysis.json：导出脚本不会自动将它加入 ZIP，单独复制到个人电脑。
- booking-run/sft/adapter/ 和 booking-run/opd/adapter/：单独备份，留待抽查。
  不放进最终提交的 ZIP。
- 可同时备份完整 booking-run/ 到自己的存储空间，方便排错。
- 在个人电脑确认 ZIP 可以打开，文件复制完成后再离开或结束会话。

回个人电脑后
1. 解压 part2-analysis.zip，在解压目录重跑 check_analysis.py 和
   analyze_results.py；这些分析不需要 GPU，也不需要训练环境。
2. 按 REPORT_OUTLINE.txt 选取真实案例并写报告。
3. 报告正文最多 2 页，参考文献与附录合计最多额外 2 页。
4. 把 report.pdf、analysis.json 和任何自定义分析脚本加入 ZIP 顶层。
   顶层同时应有 analysis_exercises.py、课程辅助脚本和 booking-run/。
5. 检查 ZIP 无模型权重或 LoRA adapters，每组向 Blackboard 提交一次。
   Handbook 截止时间：12 月 11 日 23:59。P2 与 P1 沿用同一小组。

概念速查（需要能够解释自己的实现）
- MATH pass@1：每题正确 draw 数 / 4，再对题目平均。
  同一 level 可直接用该 level 的正确 draw 总数 / (4 × 题数)。
- MATH 胜负：逐题比较 SFT 与 OPD 的正确 draw 数；相等即平局。
- IFEval pass@4：四次 draw 中至少一次通过全部指令。
  retained=原模型通过且 adapter 通过；lost=原通过、adapter 不通过；
  gained=原不通过、adapter 通过；still_failing=二者都不通过。
  一个 prompt 对每个 adapter 只计入一个类别。
- 提升百分点 = 100 × (adapter pass@1 - original pass@1)。
- 距教师差距 = 100 × (teacher pass@1 - adapter pass@1)，保留符号。
- OPD：学生先生成回答，教师在学生回答的前缀上提供 next-token 分布；
  不是把离线教师解答当作 OPD 的训练序列。
- SFT 与 OPD 不仅回答来源不同，loss 和训练预算也不同。
  结论只能描述本次默认实验支持的发现，不强行归因为单一因素。

依据：仓库根目录 DDA5001_P2_Project_Handbook.pdf、p2/README.md、
p2/AGENTS.md 及所提供的脚本。
