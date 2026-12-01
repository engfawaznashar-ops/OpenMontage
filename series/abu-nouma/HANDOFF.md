# صالون أبو نومة — ملف التسليم (لإكمال السلسلة على جهاز فواز)

> **للجلسة الجديدة (Claude على جهاز فواز):** اقرأ هذا الملف كامل قبل أي خطوة. فيه حالة السلسلة، والقواعد اللي اتفقنا عليها مع فواز، وطريقة إنتاج الحلقة خطوة بخطوة. فواز أعطى صلاحيات كاملة على جهازه عشان تكمل بدون ما تسأله عن كل خطوة. **اسأله فقط** لو في قرار ما ينحسم من هذا الملف (مثل صرف كريدت كبير غير متوقع).

آخر تحديث: الثلاثاء 1 ديسمبر 2026.

**ملفات البداية:**
- **برومبت البداية الكامل** وخطوات تجهيز أي جهاز: `START_PROMPT.md`
- **تجهيز الأدوات:** `bash series/abu-nouma/setup.sh`
- **أمر مختصر في Claude Code:** `/abu-nouma 11`
- **مهارة السلسلة:** `.claude/skills/abu-nouma-episode/`

---

## 1) وين وصلنا

- **الحلقات 1–10 كلها مجدولة** على Metricool. المعرّفات والمواعيد في `docs/PUBLISHING_LOG.md`.
- **الحلقة 10 «العطش»** محدّثة بأسلوب الموسيقى الجديد (على طريقة «مكتب ذيب») ومجدولة الاثنين 7 ديسمبر.
- **تحديث 1 ديسمبر (جلسة جهاز فواز):**
  - **الحلقة 12 مجدولة** الجمعة 11 ديسمبر (المعرّفات في السجل). X على 19:45 بسبب تعارض.
  - **الحلقة 11 جاهزة ما عدا لقطة C:** تحريكها خرب (الباب الدوّار صار باب زجاج، ووجه أبو نومة تغيّر آخر اللقطة). إعادة اللقطة تحتاج موافقة فواز لأنها ترفع تكلفة الحلقة لحوالي 24,600. الملفات في `projects/abu-nouma-ep11/` ودالة `ep11()` جاهزة.
  - أدوات جديدة في `tools/`: `vo_check.py` (فحص التعليق في الميكس النهائي)، و`tighten.py` (تقصير الوقفات داخل الجملة)، و`occlude.py` (يرجّع الأجسام اللي تمر قدام السبورة فوق الطباشير)، و`endcard_finale.py` (بطاقة ختام بسطر «تابعنا… والجاي أحلى!»).
  - قاعدة: اللقطات بسرعتها الأصلية (8 ث)، بدون تبطيء تحت 0.9×. لو التعليق طويل، قصّر الوقفات بـ `tighten.py`.
- **الباقي (قبل تحديث 1 ديسمبر):**
  - **الحلقة 11 «اللوحة الكبيرة»**: الموعد المقترح الأربعاء 9 ديسمبر.
    - القصة: يصرف كل فلوسه على لوحة إعلان ضخمة، والخدمة نفسها تعبانة. الناس تجي بسبب الإعلان وتطلع زعلانة.
    - الدرس: «التسويق ما يصلّح منتج سيئ… سوّق بعد ما تصلّح».
  - **الحلقة 12 «أبو نومة يصحى»** (الختام): الموعد المقترح الجمعة 11 ديسمبر.
    - القصة: يطبّق كل الدروس، يرجع الطابور، وسريع هو اللي يغار.
    - الدرس: «الصحوة تجي متأخرة… بس تجي». ما فيها تشويق لحلقة جاية؛ بدلها «شكرًا لمتابعتكم السلسلة» أو دعوة لمتابعة الحساب.
- **قرار معلّق مع فواز:** الحلقتين 8 و9 (مجدولة 3 و5 ديسمبر) فيها الموسيقى الهادية القديمة. اقترحنا نحدّثها بأسلوب الذيب قبل نشرها.
  - القرار عند فواز. لو وافق: نفس خطوات القسم 6، ثم `updateScheduledPost` للمنشورات الخمسة لكل حلقة (المعرّفات في السجل).
  - الحلقة 7 نزلت أصلاً، فلا تُعدَّل.

---

## 2) قواعد ثابتة من فواز (لا تتغيّر)

1. **النص العربي كله داخل المشهد:** طباشير على اللوح، دهان على اللافتات، حبر على الورق. **ممنوع** شريط ترجمة أو نص فوق الفيديو (فواز يعتبرها غير احترافية).
2. **الصوت:**
   - ElevenLabs بنموذج **eleven_v4**.
   - صوت **«جداوي» (Jeddawi)**، رقمه `yXEnnEln9armDCyhkXcA`.
   - لهجة سعودية، و`generations_count: 1`.
3. **موسيقى ومؤثرات حماسية مثل «مكتب ذيب»:**
   - بيت ويسترن-تراب بسرعة 143 BPM، شغّال طول المقطع ويوطى تلقائياً تحت التعليق.
   - «ووش» مع كل انتقال مشهد، و«بووم» مع لحظة الكشف.
   - خدش أسطوانة يوقف الموسيقى قبل الصدمة، وصوت يتصاعد قبل التجميد.
   - التفاصيل في القسم 5.
4. **مؤثرات متزامنة مع الحركة:** عملات، مطر، ريح، وغيرها.
5. **غلاف حماسي** مضمّن كأول 0.6 ثانية، ومرفق داخل الـ MP4، ومرسل كـ `videoThumbnailUrl` لكل المنصات ما عدا X.
6. **بطاقة «إعداد: م. فواز نشار»** مع أيقونات السوشال في آخر 2.5 ثانية: `assets/endcard.mp4`.
7. **النشر على Metricool** لخمس منصات: TikTok، وYouTube Shorts، وFacebook Reel، وLinkedIn، وX.
8. **إفصاح الذكاء الاصطناعي:**
   - `isAigc: true` في TikTok، و`isAiGeneratedContent: true` في YouTube.
   - سطر الإفصاح في كل كابشن، وفي X يكون في أول تعليق.
9. **الأرقام:** على اللوح نستخدم الأرقام الغربية «100» لأن الصفر العربي يطلع مثل النقطة. في الكابشن عادي نستخدم ١٠.
10. **خصوصية:** لا ترسل بريد فواز أو بياناته الشخصية لأي خدمة خارجية.

---

## 3) الأدوات والحسابات

| الشيء | القيمة |
|---|---|
| Metricool brand | `7431750` · المنطقة الزمنية `Asia/Riyadh` |
| مواعيد السلسلة (الرياض) | LinkedIn 09:00 · YouTube 17:00 · TikTok 19:00 · X 19:30 · Facebook Reel 20:00 |
| ElevenLabs flow | `gtLd6bwCaqUE7TP2O1OM` (كل توليدات السلسلة عليه) |
| رصيد ElevenLabs | تقريباً 78,000 كريدت متبقي هذا الشهر (1 ديسمبر) |
| Higgsfield | **الرصيد خلص** (0.22). `media_upload` + `media_confirm` **لسا يشتغلون بدون رصيد**، ونستخدمهم لرفع الفيديو والغلاف وأخذ رابط عام لـ Metricool |
| تحريك اللقطات | **ElevenLabs `kling-3-pro`** (فواز وافق): `duration_secs: 8`، `aspect_ratio: "9:16"`، `generate_audio: false`، `resolution: "1080p"`. التكلفة تقريباً 5,430 كريدت للقطة |
| توليد الصور المفتاحية | كان على Higgsfield `gpt_image_2_6` مع مرجعين. بما إن الرصيد خلص، استخدم ElevenLabs `gpt-image-2` أو `gemini-3-pro-image` مع المراجع في `assets/refs/` (ارفعها بـ `creative_attach_reference_file`، أو من رابط Higgsfield العام المذكور تحت) |
| مراجع الشكل | `assets/refs/ref_main_saloon_030a1035.jpg` (المرجع الأساسي للصالون وأبو نومة)، و`ref_second_8f0f44d1.jpg`، و`ep10_A/B/C.jpg` (أحدث لقطات ثابتة الشكل) |

**روابط عامة للمرجعين (لـ `creative_attach_reference_file`):**
- `https://d8j0ntlcm91z4.cloudfront.net/user_39eAKaCH2PidZ0ELqWRZzivJai0/hf_20261121_085943_030a1035-8f66-418c-be36-297dcab752de.png`
- `https://d2ol7oe51mr4n9.cloudfront.net/user_39eAKaCH2PidZ0ELqWRZzivJai0/8f0f44d1-3224-4c2d-9ff5-29dc18b398ba.png`

**قواعد برومبت الصور:**
- الكاميرا ثابتة، والسبورة في أسفل اليسار **فاضية**، ولافتة الحائط **فاضية**، و**بدون أي نص**.
- نفس الشخصيات: أبو نومة سمين بشنب كبير وصدرية سوداء وقميص أبيض.

**برومبت الفيديو:**
- يبدأ بـ «Locked-off static camera, no camera movement.»
- ينتهي بـ «The chalkboard in the lower-left foreground stays completely still and blank. Exaggerated comedic acting, painterly animated look, consistent characters.»
- `negative_prompt`: `text, letters, writing, words, camera movement, zoom, pan, morphing faces, extra limbs`

**ملاحظة ElevenLabs:**
- `creative_generate_video` ما يقبل مدة أو أبعاد.
- عشان كذا: `creative_add_flow_node` مع `model_parameters` و`connect_from` (عقدة الصورة المرجعية)، ثم `creative_run_flow_nodes`.

---

## 4) هيكل الحلقة (الزمن)

- الفيديو الأساسي **24 ثانية**: ثلاث لقطات. في ح10 كانت A=10 ثواني (مبطّأة ×1.25)، وB=7، وC=7. وزّعها حسب طول التعليق.
- **24 → ~26:** تجميد آخر فريم من اللقطة الثالثة مع زوم 1.3 على السبورة، وآخر سطر حساب ينكتب أثناء التجميد.
- **~26 → النهاية (~44.6):** لقطة قريبة للسبورة (`chalkboard.jpg`). الدرس ينكتب بالطباشير سطر سطر متزامن مع الكلمات، ثم يُمسح ويُكتب التشويق.
- التعليق 6 مقاطع، مثل ح10:
  - v1 تقديم
  - v2 الغلطة
  - v3 العاقبة
  - v4 الحسبة على اللوح
  - v5 الدرس
  - v6 التشويق
- **الفيديو النهائي** = الغلاف 0.6 ثانية + الماستر + بطاقة الإعداد 2.5 ثانية. يعني تقريباً 47.7 ثانية.

---

## 5) الموسيقى والمؤثرات (أسلوب الذيب)

**الملفات في `assets/audio/`:**
- `theme_b.mp3`: البيت (143.5 BPM). الدروب يبدأ عند **6.444 ث**، وفيه نقطة دخول قوية عند **27.016 ث**.
- `whoosh.mp3`، `impact.mp3`، `riser.mp3`، `scratch.mp3`.
- `fx_chalk/pop/ching/knock`، و`sfx_coins`.

**السكربت `tools/hype_mix.py`** يبني صوت الفيديو النهائي كامل (47.7 ث، على الخط الزمني النهائي، يعني بعد إزاحة الغلاف +0.6) من ملف spec. انظر `examples/ep10/hype_spec.json`:
- **تحت التعليق:** الموسيقى `vol 0.22`، والضغط الجانبي `ratio 6`. الفرق عن الصوت تقريباً 7–10 dB.
- **المقطع الأول:** `theme_b[6.444 → لحظة الصدمة]` من الثانية 0.
- **الصدمة («صفر!» في ح10):** `scratch.mp3` يوقف الموسيقى، ثم `riser.mp3` بهدوء، ثم `impact.mp3` بعد ما تخلص الجملة. لا تخلّي الـ riser أو الـ impact فوق الكلام.
- **المقطع الثاني:** `theme_b[27.016 → 48]` يبدأ مع لقطة السبورة القريبة، وينتهي بالـ stab الأخير على بطاقة الإعداد.
- **«ووش»** قبل كل قطع بـ 0.4 ث. و**`impact`** على كتابة الرقم المهم وعلى بداية الغلاف.
- **فحص إلزامي:**
  - فرّغ الصوت النهائي بـ faster-whisper (`small`، `int8`، `language=ar`).
  - تأكد إن كل جمل التعليق مسموعة.
  - في ح10 كانت «بس ما نسوا» و«راحوا كلهم لسريع» ضايعة تحت المطر والـ riser، وانحلّت بتخفيض المؤثرات وتأخير الـ impact.

---

## 6) خطوات إنتاج حلقة (بالترتيب)

مجلد الحلقة: `projects/abu-nouma-epNN/` وفيه `assets/{images,video,audio,thumbs}` و`hf/media` و`renders`. ملاحظة: `projects/` مستثنى من git.

1. **صور مفتاحية A/B/C** (9:16) بالمراجع، مع سبورة ولافتة فاضيتين.
2. **تحريك** كل صورة بـ kling-3-pro لمدة 8 ثواني. اسحبها بـ curl من `content_url`.
3. **فحص:** ستريب من 5 فريمات لكل لقطة، وتأكد إن السبورة واللافتة ثابتة وما عليها كتابة. لو الذكاء الاصطناعي كتب شي، غطّه برقعة سبورة نظيفة من أول فريم، مثل ما سوينا في ح6.
4. **التعليق:** 6 مقاطع eleven_v4 بصوت جداوي، واحد واحد (مو بالتوازي).
5. **قص الصمت:**
   ```
   silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse
   ```
   بـ 48 كيلوهرتز ومونو، والناتج `vN_t.wav`.
6. **توقيت الكلمات:** faster-whisper مع `word_timestamps`. على التوقيت تتزامن كتابة الطباشير والمؤثرات.
7. **المؤثرات الخاصة بالمشهد:** 2–3 مؤثرات بـ ElevenLabs SFX (`eleven_text_to_sound_v3`، 8 ثواني).
8. **الفيديو الأساسي:**
   ```
   scale=1080:1920,setsar=1,fps=30
   ```
   ثم concat إلى `hf/media/base.mp4` (24 ث). وخذ الفريز من آخر فريم في اللقطة الثالثة.
9. **قياس الأسطح:** شبكة إحداثيات على الفريم لزوايا السبورة (TL، TR، BR، BL) وصندوق اللافتة. في ح10:
   - السبورة `[(80,1283),(322,1230),(414,1655),(182,1784)]`
   - اللافتة `(725,262,1048,402)`
10. **التركيب:**
    - أضف دالة `epNN()` في `tools/build_v2.py` قبل `if __name__ == '__main__'`، على نمط `ep10()`.
    - شغّل `python3 tools/build_v2.py epNN`.
    - داخل مجلد `hf`: `npx hyperframes lint`، ثم `npx hyperframes snapshot --at ...`، وراجع الصور.
    - ملاحظة: الماستر يحتاج `hf/media/mix.wav`. حط فيه ميكس مبدئي (تعليق + طباشير) عشان العرض. الصوت النهائي ينبني بـ `hype_mix.py`.
11. **العرض:**
    ```
    npx hyperframes render --quality high --fps 30 --workers 2 -o ../renders/epNN_master.mp4
    ```
12. **الغلاف:**
    - انسخ `assets/thumb/` لمجلد الحلقة، وبدّل نص العنوان (سطرين قصيرين، 150px) ورقم الحلقة.
    - `art_v.png` من صورة مفتاحية.
    - شغّل `node shot.js` (يحتاج playwright) للحصول على `cover_epNN_9x16.png` و`.jpg`.
13. **مقدمة الغلاف** `cover_intro.mov`: زوم 0.6 ثانية على الغلاف. الأمر في القسم 7.
14. **الصوت النهائي:**
    ```
    python3 tools/hype_mix.py hype_spec.json post_mix_raw.wav
    ```
15. **التجميع:**
    ```
    ffmpeg -i cover_intro.mov -i epNN_master.mp4 -i assets/endcard.mp4 -i post_mix_raw.wav \
      -filter_complex "[0:v]fps=30,setsar=1[v0];[1:v]fps=30,setsar=1[v1];[2:v]fps=30,setsar=1[v2];[v0][v1][v2]concat=n=3:v=1:a=0[v];[3:a]loudnorm=I=-14:TP=-2:LRA=11,aresample=48000[an]" \
      -map "[v]" -map "[an]" -c:v libx264 -crf 19 -preset slow -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -shortest -movflags +faststart renders/epNN_post.mp4
    python3 tools/loud.py renders/epNN_post.mp4   # لازم PASS
    ffmpeg -i renders/epNN_post.mp4 -i cover.jpg -map 0 -map 1 -c copy -disposition:v:1 attached_pic -metadata title="صالون أبو نومة | الحلقة NN: …" renders/epNN_abu_nouma_FINAL.mp4
    ```
16. **الكابشنات** `renders/captions_epNN.md` على نمط `examples/ep10/captions_ep10.md`، مع عنوان لكل منصة.
17. **الرفع:** Higgsfield `media_upload` ثم PUT بـ curl مع الهيدر `If-None-Match: *`، ثم `media_confirm`. ارفع الفيديو والغلاف، وخذ رابط `d2ol7oe51mr4n9.cloudfront.net`.
18. **الجدولة:**
    - **أولاً:** `getScheduledPosts` لليوم كامل، عشان تتأكد إن مواعيد السلسلة فاضية. اليوم عادة فيه منشورات «مكتب ذيب» و«مكتب سند» و«ورشة لمّاح».
    - بعدين `createScheduledPost` **واحد واحد** للمنصات الخمس، بنفس بنية ح10 (أمثلة الحقول تحت).
    - بعد الجدولة: `getScheduledPosts` مرة ثانية، وتأكد إن كل منصة فيها منشور واحد بدون تكرار.
19. **تحديث** `docs/PUBLISHING_LOG.md` (والنسخة الأصلية في `projects/bartender-out-cold/PUBLISHING_LOG.md` لو موجودة)، ثم أرسل الملفات لفواز.

**بنية منشورات Metricool (من ح10):**
- **TikTok:** `tiktokData: {privacyOption: PUBLIC_TO_EVERYONE, title: "…| صالون أبو نومة حNN", isAigc: true, autoAddMusic: false, …}`، مع `videoThumbnailUrl`.
- **YouTube:** `youtubeData: {title: "… | صالون أبو نومة حNN #Shorts", type: "short", privacy: "public", category: "COMEDY", madeForKids: false, isAiGeneratedContent: true, tags: [...]}`.
- **Facebook:** `facebookData: {type: "REEL", title: "…"}`.
- **LinkedIn:** `linkedinData: {previewIncluded: true, type: "post"}`.
- **X:** `twitterData: {tags: []}`، والإفصاح في `firstCommentText`. بدون `videoThumbnailUrl`.

---

## 7) أوامر مساعدة

**مقدمة الغلاف:**
```
ffmpeg -y -loop 1 -t 0.6 -i cover_epNN_9x16.png -i assets/audio/fx_pop.mp3 -filter_complex "[0]scale=1188:2112,zoompan=z='1.0+0.06*on/18':d=18:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,format=yuv420p[v];[1]atrim=0:0.6,volume=0.7,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=0.6[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 16 -c:a pcm_s16le -t 0.6 renders/cover_intro.mov
```

**`build_v2.py`:**
- يقرأ المشاريع من `ABU_PROJECTS`. الافتراضي `../../projects` نسبة لمجلد الأدوات.
- الخطوط وصورة السبورة من الكِت.
- **دوال الكتابة:**
  - `write_line(js, '#id', t, d)`: كتابة سطر طباشير من اليمين لليسار.
  - `chalk_closeup(...)`: لقطة الدرس والتشويق.
  - `sign_html(...)`: اللافتة المدهونة. بالافتراضي «صالون / أبو نومة»، وتقدر تمرر نص ثاني مثل «سريع».
  - `quad_html(...)`: نص على سطح مائل مثل السبورة.

**المتطلبات على الجهاز:**
- ffmpeg.
- Python مع `faster-whisper` و`numpy` و`librosa` و`Pillow`.
- Node مع `playwright` (للغلاف) و`npx hyperframes` (موجود في OpenMontage).
- موصلات Claude: ElevenLabs (الكامل، فيه الفيديو والموسيقى)، وHiggsfield، وMetricool.
