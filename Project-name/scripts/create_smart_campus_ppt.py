from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

def create_smart_campus_ppt():
    # 创建演示文稿对象
    prs = Presentation()

    # 1. 标题页
    slide_layout = prs.slide_layouts[0] # 标题幻灯片布局
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "智慧校园整体解决方案"
    subtitle.text = "构建安全、智能、高效的现代化校园\n\n汇报人：[您的名字]"

    # 2. 目录页
    slide_layout = prs.slide_layouts[1] # 标题和内容布局
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "目录"
    body = slide.shapes.placeholders[1]
    tf = body.text_frame
    tf.text = "1. 建设背景与需求\n" \
              "2. 总体架构设计\n" \
              "3. 核心功能场景\n" \
              "4. 建设价值与展望"

    # 3. 建设背景
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "1. 建设背景与需求"
    body = slide.shapes.placeholders[1]
    tf = body.text_frame
    tf.text = "政策导向："
    p = tf.add_paragraph()
    p.text = "国家教育数字化战略行动，推动教育信息化向数字化转型。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "现实挑战："
    p = tf.add_paragraph()
    p.text = "信息孤岛严重，数据不互通。"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "管理效率低下，依赖人工操作。"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "服务体验不佳，师生办事繁琐。"
    p.level = 1

    # 4. 总体架构
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "2. 总体架构设计"
    body = slide.shapes.placeholders[1]
    tf = body.text_frame
    tf.text = "“1 + N + M” 架构体系"
    
    p = tf.add_paragraph()
    p.text = "1个数据中心："
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "统一数据标准，汇聚全校数据，实现数据共享与交换。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "N个应用平台："
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "智慧教学、智慧管理、智慧服务、智慧环境等业务应用。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "M个智能终端："
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "物联网传感器、摄像头、智能门锁、一卡通终端等。"
    p.level = 1

    # 5. 核心功能 - 智慧教学
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "3.1 智慧教学"
    body = slide.shapes.placeholders[1]
    tf = body.text_frame
    tf.text = "互动课堂："
    p = tf.add_paragraph()
    p.text = "支持多屏互动、远程教学、课堂录播，打破时空限制。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "个性化学习："
    p = tf.add_paragraph()
    p.text = "基于AI分析学生学习数据，提供个性化学习路径推荐。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "教学资源库："
    p = tf.add_paragraph()
    p.text = "校本资源共建共享，引入优质外部教育资源。"
    p.level = 1

    # 6. 核心功能 - 智慧管理
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "3.2 智慧管理"
    body = slide.shapes.placeholders[1]
    tf = body.text_frame
    tf.text = "平安校园："
    p = tf.add_paragraph()
    p.text = "人脸识别门禁、视频监控、危险区域预警，保障校园安全。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "后勤管理："
    p = tf.add_paragraph()
    p.text = "智能水电管控、资产全生命周期管理、报修流程自动化。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "教务管理："
    p = tf.add_paragraph()
    p.text = "智能排课、考务管理、学籍档案数字化。"
    p.level = 1

    # 7. 建设价值
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "4. 建设价值"
    body = slide.shapes.placeholders[1]
    tf = body.text_frame
    tf.text = "提升管理效率："
    p = tf.add_paragraph()
    p.text = "数据多跑路，师生少跑腿，实现管理流程扁平化、高效化。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "辅助科学决策："
    p = tf.add_paragraph()
    p.text = "基于大数据分析，为学校发展规划、资源配置提供决策依据。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "优化教学质量："
    p = tf.add_paragraph()
    p.text = "利用技术手段赋能教学，激发学生兴趣，提升教学效果。"
    p.level = 1

    # 8. 结束页
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "谢谢观看"
    subtitle = slide.placeholders[1]
    subtitle.text = "期待与您携手共建智慧校园"

    # 保存文件
    output_path = 'Project-name/智慧校园解决方案.pptx'
    prs.save(output_path)
    print(f"PPT已生成: {output_path}")

if __name__ == "__main__":
    create_smart_campus_ppt()
