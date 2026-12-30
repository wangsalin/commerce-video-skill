import json, os, subprocess, sys, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np

FONT = 'C:/Windows/Fonts/NotoSansSC-VF.ttf'
FONT_BOLD = 'C:/Windows/Fonts/Dengb.ttf'

def run(cmd):
    print('RUN', ' '.join(map(str, cmd)))
    return subprocess.run(cmd, check=True, capture_output=True, text=True)

def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding='utf-8')

def make_product_card(out, product):
    w, h = 720, 1280
    img = Image.new('RGB', (w, h), (247, 243, 237))
    d = ImageDraw.Draw(img)
    for y in range(h):
        c = (247-int(10*y/h), 243-int(8*y/h), 237-int(5*y/h))
        d.line((0, y, w, y), fill=c)
    fbig = ImageFont.truetype(FONT_BOLD, 48)
    f = ImageFont.truetype(FONT, 30)
    fsmall = ImageFont.truetype(FONT, 25)
    d.rounded_rectangle((45,40,675,160), 30, fill=(255,255,255), outline=(225,215,205), width=3)
    d.text((80,70), product['brand'], font=fbig, fill=(40,40,40))
    d.text((80,125), product['name'], font=fsmall, fill=(80,80,80))
    colors = [tuple(c) for c in product['bottle_colors']]
    centers = [260, 460] if len(colors) == 2 else [360]
    for cx, color in zip(centers, colors):
        d.rounded_rectangle((cx-100,420,cx+100,930), 35, fill=color, outline=(55,55,55), width=5)
        d.rounded_rectangle((cx-100,370,cx+100,455), 25, fill=color, outline=(55,55,55), width=5)
        d.rectangle((cx-60,338,cx+60,390), fill=(205,205,205), outline=(70,70,70), width=4)
        d.rectangle((cx-48,300,cx+48,342), fill=(170,170,170), outline=(70,70,70), width=4)
        d.rounded_rectangle((cx-80,610,cx+80,740), 15, fill=(250,250,245), outline=(120,120,120), width=2)
        d.text((cx-64,635), product['label'], font=fsmall, fill=(50,50,50))
        d.text((cx-60,685), product['size'], font=fsmall, fill=(50,50,50))
    d.rounded_rectangle((90,1000,630,1120), 25, fill=(40,40,40))
    d.text((125,1030), product['demo_text'], font=f, fill=(255,255,255))
    d.text((60,1190), 'AI 生成演示 · 商品外观按参考事实锁定', font=fsmall, fill=(100,90,80))
    img.save(out)

def make_bgm(out, duration, bpm=100):
    sr = 44100
    n = int(duration*sr)
    t = np.arange(n)/sr
    beat = 60/bpm
    y = 0.035*np.sin(2*np.pi*220*t) + 0.02*np.sin(2*np.pi*330*t)
    for k in range(int(duration/beat)+1):
        idx = int(k*beat*sr)
        ln = min(int(0.06*sr), n-idx)
        if ln > 0:
            y[idx:idx+ln] += 0.08*np.sin(2*np.pi*880*np.arange(ln)/sr)*np.exp(-np.arange(ln)/(0.02*sr))
    y = np.clip(y, -0.4, 0.4)
    with wave.open(str(out), 'wb') as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((y*32767).astype(np.int16).tobytes())

def main():
    if len(sys.argv) < 3:
        print('usage: render_video.py storyboard.json out_dir'); sys.exit(2)
    story = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig'))
    out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    duration = story['duration_s']; fps = story.get('fps',30)
    product = story['product']
    card = out/'product_card.png'; make_product_card(card, product)
    font = ImageFont.truetype(FONT, 34)
    bold = ImageFont.truetype(FONT_BOLD, 52)
    for s in story['scenes']:
        img = Image.open(card).convert('RGB')
        d = ImageDraw.Draw(img)
        if s.get('shot') == 'hook':
            d.rectangle((50,190,670,300), fill=(255,223,80))
            d.text((78,215), s['caption'], font=bold, fill=(20,20,20))
        else:
            d.rounded_rectangle((55,185,665,310), 25, fill=(255,255,255), outline=(30,30,30), width=3)
            d.text((80,220), s['caption'], font=font, fill=(30,30,30))
        d.text((55,1140), '商品事实演示 · AI 生成内容', font=font, fill=(90,85,75))
        img.save(out/(s['id']+'.png'))
    voice_path = out/'voice.mp3'
    lines = ' '.join(s['voice'] for s in story['scenes'])
    tts_script = out/'tts.py'
    tts_script.write_text("import asyncio, edge_tts\nasync def m():\n await edge_tts.Communicate(" + repr(lines) + ", 'zh-CN-XiaoxiaoNeural').save(" + repr(str(voice_path)) + ")\nasyncio.run(m())", encoding='utf-8')
    run([sys.executable, str(tts_script)])
    bgm = out/'bgm.wav'; make_bgm(bgm, duration, story.get('bpm',100))
    concat = out/'concat.txt'
    parts = []
    for s in story['scenes']:
        parts.append(f"file '{s['id']}.png'\nduration {s['end']-s['start']}\n")
    parts.append(f"file '{story['scenes'][-1]['id']}.png'\n")
    concat.write_text(''.join(parts), encoding='utf-8')
    silent = out/'silent.mp4'; mixed = out/'mixed.mp4'; final = out/'final.mp4'
    run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(concat),'-vf','scale=720:1280,format=yuv420p','-r',str(fps),'-t',str(duration),'-an',str(silent)])
    fc = '[1:a]volume=1.0[a1];[2:a]volume=0.20,afade=t=in:st=0:d=0.4,afade=t=out:st='+str(max(0,duration-0.6))+':d=0.6[a2];[a1][a2]amix=inputs=2:duration=first:dropout_transition=0[m]'
    run(['ffmpeg','-y','-i',str(silent),'-i',str(voice_path),'-i',str(bgm),'-filter_complex',fc,'-map','0:v','-map','[m]','-c:v','copy','-c:a','aac','-shortest',str(mixed)])
    run(['ffmpeg','-y','-i',str(mixed),'-vf',"subtitles='" + str(out/'captions.srt').replace('\\','/') + "':force_style='FontName=Noto Sans SC,FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=3,Shadow=0,Alignment=2,MarginV=180'",'-af','loudnorm=I=-14:TP=-1:LRA=11:print_format=summary','-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac',str(final)])
    srt = []
    def ts(x):
        ms = int(round(x*1000))
        return f'{ms//3600000:02d}:{(ms%3600000)//60000:02d}:{(ms%60000)//1000:02d},{ms%1000:03d}'
    for i,s in enumerate(story['scenes'],1):
        srt += [str(i), ts(s['start'])+' --> '+ts(s['end']), s['caption'], '']
    (out/'captions.srt').write_text('\n'.join(srt), encoding='utf-8')
    write_json(out/'audio_manifest.json', {'voice':{'voice_id':'local_edge_tts_zh-CN-XiaoxiaoNeural','path':'voice.mp3','locked':True}, 'bgm':{'path':'bgm.wav','mode':'generated_local','license':'original_synth','gain_db':-14}, 'mix':{'target_lufs':-14,'true_peak_db':-1}, 'sfx':[]})
    Image.open(out/'s01.png').save(out/'cover.png')
    print(final)

if __name__ == '__main__':
    main()


