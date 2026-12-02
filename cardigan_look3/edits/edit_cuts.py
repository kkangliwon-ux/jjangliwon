import subprocess, sys
segs=[ # file, start, end, speed
 ('v1',0.00,0.30,1.0),
 ('v1',0.66,2.50,1.4),
 ('v1',2.50,4.20,1.2),
 ('v4',0.00,1.50,1.3),
 ('v4',1.50,2.40,1.0),
 ('v4',2.40,3.96,1.2),
 ('v3',0.66,3.96,1.25),
 ('v5fix',0.75,1.20,1.0),
 ('v5fix',1.20,2.45,1.0),
 ('v5fix',2.45,3.50,1.2),
 ('v5fix',3.50,4.30,1.0),
 ('still',0.00,1.20,1.0),
]
files=sorted(set(s[0] for s in segs)); idx={f:i for i,f in enumerate(files)}
cmd=['ffmpeg','-v','error','-y']
for f in files: cmd+=['-i',f+'.mp4']
fc=[]; labels=[]
for k,(f,a,b,sp) in enumerate(segs):
    extra=',tpad=start_mode=clone:start_duration=0.5' if k==0 else ''
    fc.append(f"[{idx[f]}:v]trim=start={a}:end={b},setpts=(PTS-STARTPTS)/{sp},fps=30{extra}[s{k}]")
    labels.append(f"[s{k}]")
fc.append(''.join(labels)+f"concat=n={len(segs)}:v=1:a=0,format=yuv420p[out]")
cmd+=['-filter_complex',';'.join(fc),'-map','[out]','-an','-c:v','libx264','-crf','14','-preset','slow','-r','30',sys.argv[1]]
subprocess.run(cmd,check=True)
