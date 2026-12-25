"""Render the two-page report for this run with PyGObject, Pango and Cairo."""
import cairo, gi
gi.require_version('PangoCairo','1.0')
from gi.repository import PangoCairo,Pango
s=cairo.PDFSurface('report.pdf',595,842)
c=cairo.Context(s)
navy=(.06,.16,.26)
teal=(.01,.39,.38)
def label(t,x,y,size=10,b=False,color=navy,w=None):
    layout=PangoCairo.create_layout(c)
    f=Pango.FontDescription('Noto Sans CJK SC'+(' Bold' if b else ''))
    f.set_absolute_size(size*1024)
    layout.set_font_description(f)
    if w: layout.set_width(w*1024)
    layout.set_spacing(1400)
    layout.set_text(t,-1)
    c.set_source_rgb(*color);c.move_to(x,y);PangoCairo.show_layout(c,layout)
    width,height=layout.get_pixel_size()
    assert x+width<590,(t,width)
    return height
def p(t,size=11.1,b=False,color=navy):
    global y
    y+=label(t,41,y,size,b,color,513)+8
def h(t):
    global y
    y+=5
    p(t,14,True,teal)
def start(n,title):
    global y
    y=32
    p('DDA5001    /    PART III                                        QWEN3-4B-INSTRUCT-2507     •     GRPO',9,True,teal)
    p(title,20,True)
    label('王燕珊   226040374       /       方茜   226040370',41,799,9,False,teal)
    label(f'{n}   /   2',525,799,9,True,teal)
def table(xs,rows):
    global y
    for i,row in enumerate(rows):
        c.set_source_rgb(*(navy if not i else (.92,.96,.96) if i%2 else (.97,.98,.99)))
        c.rectangle(41,y,513,22);c.fill()
        for x,t in zip(xs,row.split('|')):
            label(t,48+x,y+3,9.3,not i,(1,1,1) if not i else navy)
        y+=22
    y+=8
def end():
    print(y)
    c.show_page()
start(1,'单次答对率提高，八次采样覆盖率略降')
p('我们对 Qwen3-4B-Instruct-2507 做了一轮 LoRA 训练。128 道 DeepScaleR 题各采样四次，共 512 条回答。只有 63 题的回答同时包含正负奖励，能为 GRPO 提供组内优劣对照。')
h('01    哪些题提供了学习信号？')
table([0,116,215,325],['组别|题数|占比|组内相对优势','全对|44|34.38%|均为零','全错|21|16.41%|均为零','有对有错|63|49.22%|正确为正，错误为负'])
p('按手册式 (1)，每条回答的优势为 Aᵢ = (rᵢ − 组均值) / (组标准差 + ε)。同组四条回答共用正分母，因而奖励相对均值的差决定方向。比例独立四舍五入。')
p('第 4 步 · dsr-7181    奖励 [1, 0, 1, 1]，均值 0.75。正确解从 455 种三点组合中扣掉三边上共线的 10 + 20 + 35 = 65 种，得到 390。第二条扣了 111 种，得到 344。三条正确回答的分子各为 +0.25，错误回答为 −0.75，后者的优势绝对值是前者单条的三倍。')
p('第 3 步 · dsr-6081    奖励 [0, 0, 0, 0]。第三条在枚举立方数时写出了 1728，但未完整交付 1331 和 1728 两个答案。四条回答的分子都为零，局部进展得不到奖励区分。极难题若次次失败，与全对题一样没有相对奖励信号，KL 正则项仍可能影响更新。')
h('02    一次答对与多次覆盖')
p('每题匹配八次采样，每条最多 4,096 个 token。若其中 c 次通过，按式 (3) 对每题计算 1 − C(8−c, k) / C(8, k) 再取平均，可选数量小于 k 时记零。AIME 合并 2024–2026 年 90 题。')
table([0,99,168,244,323,402],['基准|指标|原模型 %|GRPO %|变化 / 百分点|原模型五轮 %','MATH-500|pass@1|87.15|87.80|+0.65|87.39 ± 0.25','MATH-500|pass@4|91.94|91.59|−0.35|92.32 ± 0.36','MATH-500|pass@8|93.40|92.40|−1.00|93.76 ± 0.41','AIME|pass@1|29.44|30.83|+1.39|30.50 ± 0.75','AIME|pass@4|41.11|41.14|+0.03|41.36 ± 0.85','AIME|pass@8|45.56|44.44|−1.11|45.78 ± 0.93'])
p('末列为手册表 1 的均值 ± 样本标准差。两组单次增幅都超过一次原模型采样标准差，但 AIME 起点较低，训练后仅比五轮均值高 0.33 个百分点。两组四次变化均在一个标准差内。八次降幅分别约为 2.4 和 1.2 个标准差。这些对照只能描述重采样波动，单次训练无法估计训练方差或判定显著性。')
end()
start(2,'多采样能多覆盖多少题？')
table([0,116,198,274,349,433],['八次内至少一次对|保持|新增|丢失|均未通过|净变化','MATH-500|458|4|9|29|−5','AIME|36|4|5|45|−1'])
p('MATH-500 从 467 题降到 462 题，AIME 从 41 题降到 40 题。两者均出现手册 §2.4 所述的小 k 优势随 k 增大而反转的现象。单次成功率可以随部分题的成功次数上升而提高，覆盖率却只在跨越零次成功的门槛时改变。这些数字只描述本次模型、题集和采样预算。')
h('案例    算出正确值，为什么仍然丢分？')
p('MATH-500 · test/prealgebra/1733.json 要求只加括号，使 1 + 2 + 3 − 4 + 5 + 6 最小。原模型 draw 0–7 均未通过，训练后仅 draw 7 通过。唯一的减号最多减去 4 + 5 + 6 = 15，前三项之和为 6，所以可达下界为 −9。')
p('原模型 draw 7 已算出 6 − 15 = −9，却继续尝试其他括号，在 4,096 个 token 处被截断。GRPO 的 draw 7 说明了最大可减值，给出带框的 −9，在 3,439 个 token 时正常停止。复核中最难区分的是解题能力与按时交卷。对照推导、停止原因和最终答案后，这次新增覆盖更能说明回答成功结束，无法据此认定模型学会了新的推理方法。')
h('03    训练成本何时能收回？')
table([0,109,221,303,411],['基准|推理策略|通过率|生成 token|批次秒数','MATH-500|原模型 × 8|93.40%|5,116,534|1,943.78','MATH-500|GRPO × 1|87.80%|625,605|233.21','AIME|原模型 × 8|45.56%|2,537,497|1,554.78','AIME|GRPO × 1|30.83%|321,222|200.13'])
p('两种通过率都用八条回答估计。成本按原模型全部八条、训练后仅 draw 0 计算。590 题的生成量从 7,654,031 降到 946,827 个 token，vLLM 批次时间从 3,498.56 降到 433.33 秒。批次时间不含启动和筛选开销，也不能直接当作单个用户的等待时间。')
p('一次训练耗时 4,695 秒。只跑一套题时，训练加单次生成共 5,128.33 秒，比原模型八次多 1,629.77 秒。若题型比例和吞吐量稳定，每套节省 3,065.23 秒，约 1.53 套（904 题）后抵消训练时间。大量请求可受益于较短的生成时间，但要接受两组分别低 5.60 和 14.72 个百分点的通过率。')
p('原模型八次通过率借助标准答案判断是否至少答对一次。实际应用可归一化最终答案后多数投票，平票时用独立验证器检查推导。相同错误可能反复出现，实际选中正确答案的概率仍需另测。')
p('成员分工    王燕珊（226040374）负责训练记录、奖励分组及案例核查。方茜（226040370）负责评估指标、成本与提交包核查。',9.4,True,teal)
end()
s.finish()
