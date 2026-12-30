from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import json, sys
FONT='C:/Windows/Fonts/NotoSansSC-VF.ttf'; BOLD='C:/Windows/Fonts/Dengb.ttf'
def make(path, title, subtitle, colors, size_text):
    w,h=720,1280; im=Image.new('RGB',(w,h),(247,243,237)); d=ImageDraw.Draw(im)
    for y in range(h): d.line((0,y,w,y), fill=(247-int(10*y/h),243-int(8*y/h),237-int(5*y/h)))
    f=ImageFont.truetype(FONT,34); fb=ImageFont.truetype(BOLD,58); fs=ImageFont.truetype(FONT,26)
    d.text((55,60),title,font=fb,fill=(35,35,35)); d.text((58,135),subtitle,font=f,fill=(90,85,80))
    centers=[265,455] if len(colors)==2 else [360]
    for cx,col in zip(centers,colors):
      d.rounded_rectangle((cx-100,420,cx+100,930),35,fill=tuple(col),outline=(55,55,55),width=5)
      d.rounded_rectangle((cx-100,370,cx+100,455),25,fill=tuple(col),outline=(55,55,55),width=5)
      d.rectangle((cx-60,338,cx+60,390),fill=(205,205,205),outline=(70,70,70),width=4)
      d.rectangle((cx-48,300,cx+48,342),fill=(170,170,170),outline=(70,70,70),width=4)
      d.rounded_rectangle((cx-80,610,cx+80,740),15,fill=(250,250,245),outline=(120,120,120),width=2)
      d.text((cx-65,638),size_text,font=fs,fill=(50,50,50))
    d.text((55,1040),'正面 / 细节 / 手持比例锁图',font=f,fill=(45,45,45))
    d.text((55,1145),'AI 生成演示 · 禁止改变瓶型、瓶数、标签',font=fs,fill=(100,90,80))
    im.save(path)
make('commerce-video-skill/runs/olay/derived_lock_card_front.png','OLAY 玉兰油','精华沐浴露双瓶套装',[(239,213,180),(244,235,220)],'500g')
make('commerce-video-skill/runs/olay/derived_lock_card_detail.png','OLAY 玉兰油','标签与成分细节',[(239,213,180),(244,235,220)],'烟酰胺')
make('commerce-video-skill/runs/olay/derived_lock_card_scale.png','OLAY 玉兰油','手持比例演示',[(239,213,180),(244,235,220)],'双瓶')
make('commerce-video-skill/runs/thermo-mug/derived_lock_card_front.png','不锈钢保温杯','商品示例',[(70,75,82)],'旋盖')
make('commerce-video-skill/runs/thermo-mug/derived_lock_card_detail.png','不锈钢保温杯','旋盖细节',[(70,75,82)],'旋盖')
make('commerce-video-skill/runs/thermo-mug/derived_lock_card_scale.png','不锈钢保温杯','手持比例演示',[(70,75,82)],'未知容量')
