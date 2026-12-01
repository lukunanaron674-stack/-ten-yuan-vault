# -*- coding: utf-8 -*-
"""291 青镜圣堂四场景：A03 门槛母图 + A01 外景 + A02 主殿 + A04 维护侧廊

═══ 九张失败后的总诊断 ═══

三轮纯文生图（v3/v3b/v3c）+ 六张挂锚图（v3d/v3e×2/v3f/v3g）全部塌向工业语言：
金属拱、工字钢肋、波纹钢板、混凝土墙。逐条定位到三个真病根：

病根 1｜「一层层 / 一排排 / 一段段」+ 弧形 = 波纹钢板
        我写「钙质生长纹顺着弧度横着走」→ 等距平行纹理 → 波纹板。
        改成「层理厚薄不匀、断裂、局部互相叠压，不成平行线」。

病根 2｜把「钢铁教派接管」翻译成「箍带 + 螺栓 + 管线 + 检修口」
        这套词在图像模型里 100% 等于现代工业。
        改看 R2-01 的实际做法：钢铁接管 = **架在遗蜕上的栈桥、平台、斜撑、悬挂环**，
        是「人爬上去搭的东西」，不是「贴在骨头上的补丁」。

病根 3｜cfg=1.0 + ConditioningZeroOut
        负向词从未参与采样。所有「不要工字钢 / 不要波纹板」从第一轮起就是死字。
        只能靠正向陈述排除。

═══ 四张统一策略 ═══
  同锚（R1-10 异种村庄，厚涂/无勾线/低饱和冷雾/纯生体无钢构）
  同 STYLE / MATERIAL / COLOR 文本锚
  同 denoise 0.88
  只换 COMP + BODY
"""
import json
import sys
import urllib.request

BASE = "http://127.0.0.1:8188"
PREFIX = "674-291_style/scene4b/"
W, H = 2048, 1152
REF = "674-291_STYLE_ANCHOR_R110.png"

ANCHOR = (
    "Picture 1 is a PAINT TECHNIQUE AND FORM-LANGUAGE reference only — it is NOT a layout reference. "
    "Borrow ONLY: the dry opaque brushwork with visible bristle edges, "
    "the total absence of drawn contour lines, the large flat colour masses, "
    "the desaturated cold grey-teal palette, and the way painted grime, damp and rust are dabbed on. "
    "Also borrow its form language: everything is grown, not built — "
    "massive organic structures with no steel sections, no concrete, no masonry, no built geometry, "
    "no straight edges, no right angles, no uniform repeated spacing anywhere. "
    "Ignore entirely its subject, its camera angle, its tilt, its horizontals, its skyline and its framing. "
)

STYLE = (
    "固定《黎黎隆》氛围概念背景语言。"
    "Asset type:《黎黎隆》二维动画场景背景板。"
    "Style/medium:粗粝克制的二维厚涂概念背景，手绘大色块，低饱和，前景中景远景三层，适合动画背景分层。"
    "整张是干笔触刷出来的：色块一块一块铺上去，块与块直接相接，"
    "交界是笔毛拖出来的不规则毛边，形与形之间靠明度差分开，通篇不勾线。"
    "颜料在转折处堆得厚、在大平面上刷得薄，有些地方透出底色；纸面有颗粒和干裂的细纹。"
    "整张低饱和，像被水洗过一次；暗部掺着脏色和旧渍，明度故意不匀，只有少数几处真的亮。"
    "这是一张手绘动画背景，画在纸上，不是写实摄影，不是3D，不是建筑制图。"
)

FORM = (
    "Form language（本世界观铁律）："
    "这里的一切是长出来的，不是盖出来的。没有直边，没有直角，没有等距重复的排列，"
    "没有一块平板，没有一根标准型材。形体是钝圆的、起伏的、厚薄不匀的，"
    "像巨大的甲壳、巨兽的骨架、老树的根——表面是有机质的化石层，"
    "层理厚薄不匀、随时断裂、局部互相压住，不成平行的条纹。"
    "钢铁在这世界里从不做结构，只做客居：人爬上去搭的栈桥、平台、斜撑、吊环、扶手、绳索，"
    "尺寸不一、位置将就、看得出是后来加装的，随时能拆走。"
    "表面只有不规则的裂、塌、磨和凹，没有圆形的孔洞、圆形的凸起、圆形的装饰件；"
    "没有任何两个形体是镜像的，左右两半的曲率、高低、厚薄都不同，"
    "视点不在正中轴上的绝对对称位置。"
)

MATERIAL = (
    "Materials/textures:主体是磨秃了的旧遗蜕——表面被水和手磨得钝圆发亮，不常碰的地方积着灰，"
    "有旧水渍、干裂细缝、铁锈渗出的褐斑，斑是笔触点上去的，不是贴图。"
    "客居的金属是墨青发暗、带铁锈，边缘被磨出钝角，接缝处留着能拆的缺口；"
    "金属件之间垫着木片或薄垫，能看出是凑合着装上去的。"
    "缝隙里夹着干裂菌皮、灰紫苔层与细草；靠地面一圈被水泡出深色的潮痕，"
    "高处积着灰、低处挂着干涸的流痕，脏是常年累月堆出来的，不是泼上去的。"
    "整座空间是被文明整理过的遗蜕，不是天然洞穴，不是废墟。"
)

COLOR = (
    "P00 五色硬约束，只允许这五个色值："
    "#142A34 深墨青——暗部、金属件、承重轮廓的主色，把整体压冷；"
    "#855D8F 灰紫——附着于生体、菌脉、苔层；"
    "#913840 暗红——极小面积的程序标记点；"
    "#69D4CE 青蓝绿——真实接口最深处的一线；"
    "#CDE7E6 淡青灰——遗蜕主体就是这个冷骨白，被墨青压过一层；也是雾与亮部。"
    "整体偏冷，暖色只出现在锈迹与极少的标记点里。"
)

NEGATIVE = (
    "（记录用；cfg=1.0 + ConditioningZeroOut，本段不参与采样）"
    "工字钢 / 槽钢 / 等宽钢肋 / 波纹钢板 / 混凝土板 / 砌体砖墙 / 金属卷帘门 / 矩形开口 / "
    "门扇 / 门框 / 过梁 / 玻璃幕墙 / 绿色发光面板 / 管道内壁 / 现代工业 / 厂房仓库展厅 / "
    "米黄象牙奶油暖调 / 均匀黑描边 / 纯平涂 / 镜像对称 / 等距重复 / 规整方格地砖 / "
    "建筑渲染 / CAD线稿 / 游戏UI概念图 / 人物 / 文字水印。"
)

# ═══════════ A03 门槛 ═══════════
A03_COMP = (
    "Composition/framing:16:9 wide shot。相机站在门外正对入口，沿空间中轴直视进去，"
    "机身水平、不上仰不下俯、不侧倾；画面里横向的线（地面接缝、门槛石、广场铺石的横缝）全部水平。"
    "中央那道豁口比画面一半窄一些，四周留出能站人的空场；门口到画面前沿都是连续的石地面。"
    "豁口左边那片壳高出一大截并大幅向外翻卷、悬挑到画面上方之外；"
    "右边那片矮得多、往里塌进去一大块，露出更深的暗部；"
    "两边曲率完全不同，上沿是一条从左上往右下斜得很厉害的线。画面整体不居中对齐。"
    "左侧垂下来一条粗缆、斜插一段断木；右侧堆着一团断根与骨块，压住右下角。"
    "门外是同一座圣堂的石质广场：旧铺石大小不一、接缝歪斜、有几块整块沉下去，"
    "中轴被踩出一条稍亮的走道，石缝里有细草和浅浅水痕，再远才进雾；广场远处立着两根残柱作为尺度参照。"
    "门内外地面一样高，门槛只是一道低平的收口石，人一步就跨过去。"
)

A03_BODY = (
    "Scene/backdrop:青镜圣堂的门槛。这不是一栋砌起来的房子，是一具被掏空、被住进去的巨型遗蜕。"
    "整面墙就是它的内壁——钝圆起伏、厚薄不匀，找不出一块平的地方，也找不到任何一条直角接缝。"
    "遗蜕在正前方自然撕开一道竖向的豁口：左边那片卷到半途就断了，断口露出层层压住的致密断面，"
    "断裂处高低参差；右边那片更高、往外翻卷，边缘咬合成锯齿。"
    "两边高低不等，豁口上沿是一条斜线，上方最后一片壳横着悬挑出去遮荫，不落柱子。"
    "豁口两侧的内壁上各有一道窄长的横向凹条，嵌得跟壳面齐平，比周围更暗、边界几乎看不出来，"
    "凹条最深处只透出一线极细的暗青绿，条面有横向磨痕；"
    "它是壳上被磨出来的一道长条浅槽，不是圆孔，不是装上去的板。"
    "暗槽前的地面嵌着一排低矮的铜色卡槽，插着薄卡。"
    "地面中轴有一圈浅圆的刻线标出主位，位置往内偏半个身位，外面再套两道往里收的弧形刻线。"
    "客居的金属很少：豁口一侧钉着两三段窄箍，另一侧斜撑着一根铁杆顶着壳面，近处一道矮扶手，仅此而已。"
    "门外射进来的强光在门内地面拖出一条长亮带，一路铺到主位刻线边缘。"
)

# ═══════════ A01 外景 ═══════════
A01_COMP = (
    "Composition/framing:16:9 wide shot，远景全景，机位在低处仰望，"
    "让整座结构向上压出画面顶边，纵向压迫感来自它高过取景框。"
    "画面下方三分之一是通往入口的坡道与台阶，从中轴斜着往上引；"
    "入口是藏在结构底部的一道暗豁口，小、深、看不清内部，只有一线光。"
    "结构主体占据画面中上部并向左右两侧延伸出去，左右都不在画面内收尾，向外溢出画框。"
)

A01_BODY = (
    "Scene/backdrop:青镜圣堂的外部，从远处看它。"
    "它不是一个单体，是一片连绵长出来的遗蜕群：巨大甲壳状的躯体一座挨一座地叠着、错着，"
    "脊线高低不齐，越往远处越小、越淡，最后化进雾里，看不出尽头在哪。"
    "这些壳体之间的空隙被后来的人用栈桥、平台、斜撑、绳索连了起来，"
    "一条条横向的通路在壳与壳之间穿过，尺寸不一、位置将就，看得出是后来加装的；"
    "几处壳脊上支着细瘦的桅杆与吊环，挂着布幔和风铃一样的细碎构件。"
    "最外侧的壳体上攀着一些金属加固件，从主体向左右延展出去，像肢体一样伸向画面外。"
    "底部那个入口只是这一切里的一道暗豁口，两侧各有一点极小的青绿光。"
    "雾从低处升上来，把最下面的接缝泡软。这是一个还在往外生长的东西。"
)

# ═══════════ A02 主殿 ═══════════
A02_COMP = (
    "Composition/framing:16:9 wide shot，室内，机位在人群站立的高度，"
    "相机略微抬头看向头顶的穹顶，但保持水平不侧倾。"
    "中轴向前推，把视线的落点放在尽端那个抬起的席位上；画面下方三分之二是开阔的地面。"
)

A02_BODY = (
    "Scene/backdrop:青镜圣堂的主殿内部。"
    "整座殿是被掏空的遗蜕内部：巨兽般的骨架从两侧墙根向上拱起，在半空合拢成一道极高的穹顶，"
    "一根一根横跨过去，粗细与间隔都不匀，有的地方断开、露出更深处，有的地方互相搭着叠在一起。"
    "左侧的骨拱更低、更密、更往里挤，右侧的骨拱更高、更疏、向外撑开，两边从数量到弧度都不一样；"
    "尽端的席位不在画面正中，偏左一些。"
    "骨架之间是绷着的旧膜，被岁月烘成半透的灰，垂下来又收上去。"
    "两侧墙面上各有一处内凹的暗槽，嵌得跟骨面齐平，槽口比周围更暗、边界几乎看不出来，"
    "槽底只透出一线极细的暗青绿，槽面有横向磨痕——这是殿里唯一的仪式装置，不是镜子也不是板。"
    "尽端有一处抬起的席位，只是一块被垫高的骨台，边缘磨圆，前面有两级矮阶；"
    "席位两侧各支着一根细长的杆，垂着暗淡的布条。"
    "地面是被踩了很多年的石面，中轴有一圈浅圆的刻线，外面再套两道往里收的弧线；"
    "地面靠两侧各有一排低矮的铜色卡槽，插着薄卡。"
    "光从头顶骨拱的缝里漏下来，成一束一束斜的光柱，落在灰里、落在地上。"
    "整座殿空旷、肃静，能容下很多人站着，此刻一个也没有。"
)

# ═══════════ A04 维护侧廊 ═══════════
A04_COMP = (
    "Composition/framing:16:9 wide shot，室内侧廊，机位高度接近坐着的视线，"
    "相机斜着看进廊道，往深处收；廊道不宽，两臂张开就能碰到两侧。"
    "光从高处一侧的缝里斜着落下来，在地面和墙面上切出斜的光带。"
)

A04_BODY = (
    "Scene/backdrop:青镜圣堂内部的成员维护侧廊。"
    "这是遗蜕内部被改成照料空间的一段：壳壁钝圆起伏，被人磨得很顺手，"
    "壁面凹凸的地方刚好被拿来当架子用——凹进去的搁着卷好的布与瓶罐，凸出来的挂着几件洗过的衣物。"
    "墙根有一张低矮的维护台，台面是一块被磨得发亮的旧木，接在壳体的凸起上，"
    "台面上摆着摊开的工具、几段金属箍、一小罐油、拆下来等着装的零件，摆得随意但都在手边。"
    "台边一只矮凳，凳面上有坐塌的凹痕；再往里靠墙是一段被垫高的铺位，铺着折叠的粗布，"
    "上面搭着一件挂着的旧外套，旁边放着喝了一半的杯子。"
    "壳壁的高处有一道被凿开的窄缝，光从那里斜着切进来，"
    "照亮空气里的浮尘，也照亮台面上的一小片；其余地方沉在暗里。"
    "整条廊道有生活留下的痕迹：墙上有手扶出的浅印，地面被走出一条发白的路，"
    "角落里堆着没来得及收的碎料。这里有人一直在照料，不是仓库。"
)

VARIANTS = [
    ("A03_threshold_r2", 291411, 0.88, A03_COMP, A03_BODY),
    ("A02_main_hall_r2", 291413, 0.88, A02_COMP, A02_BODY),
]


def build(name, seed, denoise, comp, body):
    prompt = ANCHOR + STYLE + FORM + comp + MATERIAL + body + COLOR + NEGATIVE
    return {
        "1": {"class_type": "UNETLoader",
              "inputs": {"unet_name": "minimax_h3_image_pruned_w4a8.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader",
              "inputs": {"clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "type": "minimax",
                         "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_image_vae_fp16.safetensors"}},
        "4": {"class_type": "LoadImage", "inputs": {"image": REF}},
        "5": {"class_type": "MiniMaxH3ImageConditioning",
              "inputs": {"clip": ["2", 0], "vae": ["3", 0], "images": {"image_0": ["4", 0]},
                         "prompt": prompt, "width": W, "height": H}},
        "6": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["5", 0]}},
        "7": {"class_type": "KSampler",
              "inputs": {"model": ["1", 0], "seed": seed, "steps": 8, "cfg": 1.0,
                         "sampler_name": "euler", "scheduler": "simple", "denoise": denoise,
                         "positive": ["5", 0], "negative": ["6", 0], "latent_image": ["5", 1]}},
        "8": {"class_type": "VAEDecode", "inputs": {"samples": ["7", 0], "vae": ["3", 0]}},
        "9": {"class_type": "SaveImage",
              "inputs": {"filename_prefix": PREFIX + name, "images": ["8", 0]}},
    }


def post(prompt):
    data = json.dumps({"prompt": prompt, "client_id": "wb-291-scene4b"}).encode("utf-8")
    req = urllib.request.Request(BASE + "/prompt", data=data, headers={"Content-Type": "application/json"})
    op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with op.open(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for name, seed, dn, comp, body in VARIANTS:
        if only and only not in name:
            continue
        try:
            res = post(build(name, seed, dn, comp, body))
            print("QUEUED %-16s seed=%d dn=%.2f -> %s" % (name, seed, dn, res.get("prompt_id")))
        except Exception as e:
            print("FAIL", name, e, getattr(e, "read", lambda: b"")()[:600])
