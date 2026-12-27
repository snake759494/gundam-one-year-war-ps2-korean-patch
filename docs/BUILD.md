# 재빌드

준비물: Python 3(numpy, Pillow, av, imageio-ffmpeg), 원본 ISO, 서울한강체·나눔스퀘어 네오 글꼴, xdelta3. 작업 폴더에 원본 ISO와 글꼴을 두고 `translation/`을 `trans/`로 바꿔 놓는다.

```powershell
python tools/mkko.py      # 자막 원고를 movie_ko.txt 로 합침
python tools/mvall.py     # 동영상에 자막을 입혀 다시 부호화
python tools/build.py     # 그림을 그려 (Korean).iso 생성
python tools/verify.py    # 원본과 전체 대조, 해시 기록
xdelta3 -e -0 -S none -f -s 'Kidou Senshi Gundam - Ichinen Sensou (Japan).iso' 'Kidou Senshi Gundam - Ichinen Sensou (Korean).iso' Gundam_One_Year_War_PS2_KO_v1.0.xdelta
```

그림 목록(`work/tim.pkl`, `work/ids.json`)은 원본에서 뽑아 만든 중간 자료라 저장소에 없다. 그래서 이 저장소만으로는 바로 빌드되지 않으며, 제작 방법을 살펴보기 위한 자료다.
