#!/usr/bin/env python3
"""Draws the icons of SETUP.EXE (S1: a floppy with an arrow to the hard
disk) and QDUNINST.EXE (U2: the QuadDesk grid with a red X): 32x32, the 16
Windows 3.1 colours (D-150). Writes src/setup/SETUP.ICO and UNINST.ICO."""
import os
import struct
PAL=[(0,0,0),(128,0,0),(0,128,0),(128,128,0),(0,0,128),(128,0,128),(0,128,128),(192,192,192),
     (128,128,128),(255,0,0),(0,255,0),(255,255,0),(0,0,255),(255,0,255),(0,255,255),(255,255,255)]
K,MAROON,GREEN,OLIVE,NAVY,PURPLE,TEAL,SILVER,GREY,RED,LIME,YELLOW,BLUE,FUCHSIA,CYAN,WHITE=range(16)
class Icon:
    def __init__(s): s.p=[[None]*32 for _ in range(32)]
    def px(s,x,y,c):
        if 0<=x<32 and 0<=y<32: s.p[y][x]=c
    def rect(s,l,t,r,b,c):
        for y in range(t,b):
            for x in range(l,r): s.px(x,y,c)
    def frame(s,l,t,r,b,c):
        for x in range(l,r): s.px(x,t,c); s.px(x,b-1,c)
        for y in range(t,b): s.px(l,y,c); s.px(r-1,y,c)
    def line(s,x0,y0,x1,y1,c,w=1):
        n=max(abs(x1-x0),abs(y1-y0))
        for i in range(n+1):
            x=round(x0+(x1-x0)*i/n); y=round(y0+(y1-y0)*i/n)
            for dx in range(w):
                for dy in range(w): s.px(x+dx,y+dy,c)
    def ico(s,path):
        xor=bytearray(); andm=bytearray()
        for y in range(31,-1,-1):
            row=s.p[y]
            for x in range(0,32,2): xor.append(((row[x] or 0)<<4)|(row[x+1] or 0))
            bits=0
            for x in range(32): bits=(bits<<1)|(1 if row[x] is None else 0)
            andm+=struct.pack('>I',bits)
        bih=struct.pack('<IiiHHIIiiII',40,32,64,1,4,0,len(xor)+len(andm),0,0,16,0)
        palb=b''.join(struct.pack('BBBB',b,g,r,0) for r,g,b in PAL)
        img=bih+palb+bytes(xor)+bytes(andm)
        open(path,'wb').write(struct.pack('<HHH',0,1,1)+struct.pack('<BBBBHHII',32,32,16,0,1,4,len(img),22)+img)

def grid(I,l,t,big=False):
    """The QuadDesk live icon, 32x32 at (l,t) when big, else a 14x14 version."""
    if big:
        I.rect(l,t,l+32,t+32,K); I.rect(l+2,t+2,l+30,t+30,SILVER)
        for i in range(4):
            x=l+4+(i%2)*13; y=t+4+(i//2)*13; a=i==0
            I.rect(x,y,x+11,y+11,K); I.rect(x+1,y+1,x+10,y+10,NAVY if a else WHITE)
            I.rect(x+1,y+1,x+10,y+3,CYAN if a else GREY)
    else:
        I.rect(l,t,l+15,t+15,K); I.rect(l+1,t+1,l+14,t+14,SILVER)
        for i in range(4):
            x=l+2+(i%2)*6; y=t+2+(i//2)*6; a=i==0
            I.rect(x,y,x+5,y+5,K); I.rect(x+1,y+1,x+4,y+4,NAVY if a else WHITE)

def floppy(I,l,t):
    """3.5" floppy, 16x16."""
    I.rect(l,t,l+16,t+16,K); I.rect(l+1,t+1,l+15,t+15,NAVY)
    I.rect(l+4,t+1,l+12,t+6,SILVER); I.rect(l+9,t+2,l+11,t+5,NAVY)     # shutter
    I.rect(l+3,t+8,l+13,t+15,WHITE); I.line(l+4,t+10,l+11,t+10,GREY); I.line(l+4,t+12,l+11,t+12,GREY)
    I.px(l+14,t+14,K)

def harddisk(I,l,t):
    """Hard disk / PC drive box, 18x10."""
    I.rect(l,t,l+18,t+10,K); I.rect(l+1,t+1,l+17,t+9,SILVER)
    I.line(l+1,t+8,l+16,t+8,GREY); I.line(l+16,t+1,l+16,t+8,GREY)
    I.line(l+1,t+1,l+15,t+1,WHITE); I.line(l+1,t+1,l+1,t+7,WHITE)
    I.rect(l+3,t+4,l+11,t+6,GREY); I.rect(l+13,t+4,l+15,t+6,LIME)

def arrow_dr(I,x,y,c=GREEN):
    """Thick arrow pointing down-right, tip at (x,y)."""
    I.line(x-9,y-9,x-2,y-2,c,3)
    I.rect(x-6,y-1,x+1,y+2,c); I.rect(x-1,y-6,x+2,y+1,c)


def arrow(I,tx,ty,d,c=GREEN,n=10):
    """Pixel arrow with black outline, tip at (tx,ty). d: 'dr', 'r' or 'ur'."""
    sx,sy={'dr':(-1,-1),'r':(-1,0),'ur':(-1,1),'dl':(1,-1)}[d]
    pts=set()
    if d=='r':
        for i in range(n):                       # shaft, 3 px high
            for w in (-1,0,1): pts.add((tx-4-i,ty+w))
        for a in range(5):                       # head
            for b in range(-a,a+1): pts.add((tx-4+a- (4-0) +4 - a + a, ty+b)) if False else None
        for a in range(5):
            for b in range(-(4-a),(4-a)+1): pts.add((tx-4+a,ty+b))
    else:
        for i in range(n):                       # diagonal shaft, 3 px thick
            x=tx+sx*(3+i); y=ty+sy*(3+i)
            pts.update({(x,y),(x+1,y),(x,y-sy)})
        for a in range(6):                       # right-angle head at the tip
            for b in range(6-a):
                pts.add((tx+sx*a,ty+sy*b))
    for (x,y) in pts:                            # outline
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                if (x+dx,y+dy) not in pts: I.px(x+dx,y+dy,K)
    for (x,y) in pts: I.px(x,y,c)

def trash(I,l,t):
    """Waste bin, 14x18."""
    I.rect(l,t+3,l+14,t+18,K); I.rect(l+1,t+4,l+13,t+17,SILVER)
    for x in (l+4,l+7,l+10): I.line(x,t+5,x,t+15,GREY)
    I.rect(l-1,t+1,l+15,t+4,K); I.rect(l,t+2,l+14,t+3,GREY)            # lid
    I.rect(l+5,t,l+9,t+2,K)

def redx(I,l,t,size,w=3):
    I.line(l,t,l+size-w,t+size-w,RED,w); I.line(l+size-w,t,l,t+size-w,RED,w)


S=Icon(); floppy(S,1,1); harddisk(S,13,21); arrow(S,24,18,'dr')
U=Icon(); grid(U,0,0,True)
U.line(3,3,26,26,K,5); U.line(26,3,3,26,K,5); redx(U,4,4,24,3)

HERE=os.path.dirname(os.path.abspath(__file__))
S.ico(os.path.join(HERE,'..','src','setup','SETUP.ICO'))
U.ico(os.path.join(HERE,'..','src','setup','UNINST.ICO'))
print('SETUP.ICO and UNINST.ICO written')
