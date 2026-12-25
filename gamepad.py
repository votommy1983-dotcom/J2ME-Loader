import re
p='app/src/main/java/javax/microedition/lcdui/keyboard/VirtualKeyboard.java'
s=open(p,encoding='utf-8').read()

def sub(pat,new):
    global s
    s,n=re.subn(pat,lambda m:new,s,flags=re.S)
    assert n==1,(pat,n)

sub(r'keypad\[KEY_FIRE\] = new VirtualKey\(Canvas\.KEY_FIRE, "F"\);',
'''keypad[KEY_FIRE] = new VirtualKey(Canvas.KEY_FIRE, "A");
keypad[KEY_NUM1] = new VirtualKey(Canvas.KEY_NUM1, "X");
keypad[KEY_NUM3] = new VirtualKey(Canvas.KEY_NUM1 + 2, "Y");
keypad[KEY_NUM5] = new VirtualKey(Canvas.KEY_NUM1 + 4, "B");''')

# key, goc, vi tri, hien
L='''C SCREEN INT_SOUTHWEST 0
DOWN_LEFT C EXT_NORTH 0
DOWN DOWN_LEFT EXT_EAST 1
DOWN_RIGHT DOWN EXT_EAST 0
LEFT DOWN_LEFT EXT_NORTH 1
RIGHT DOWN_RIGHT EXT_NORTH 1
UP_LEFT LEFT EXT_NORTH 0
UP UP_LEFT EXT_EAST 1
UP_RIGHT UP EXT_EAST 0
SOFT_LEFT UP_LEFT EXT_NORTH 1
D SCREEN INT_SOUTHEAST 0
FIRE D EXT_WEST 1
NUM5 D EXT_NORTH 1
NUM2 FIRE EXT_NORTH 0
NUM1 NUM2 EXT_WEST 1
NUM3 NUM2 EXT_NORTH 1
NUM4 NUM5 EXT_NORTH 0
SOFT_RIGHT NUM4 EXT_NORTH 1
NUM0 SCREEN INT_SOUTH 1
STAR NUM0 EXT_WEST 1
POUND NUM0 EXT_EAST 1
NUM6 SCREEN INT_NORTH 0
NUM7 SCREEN INT_NORTH 0
NUM8 SCREEN INT_NORTH 0
NUM9 SCREEN INT_NORTH 0
A SCREEN INT_NORTH 0
B SCREEN INT_NORTH 0
MENU SCREEN INT_NORTH 0'''
code='default:\nArrays.fill(keyScales, 1.0f);\n'
for line in L.split('\n'):
    k,o,m,v=line.split()
    o=o if o=='SCREEN' else 'KEY_'+o
    code+=f'setSnap(KEY_{k}, {o}, RectSnap.{m}, {"true" if v=="1" else "false"});\n'
sub(r'default:\s*Arrays\.fill\(keyScales, 1\.0f\);.*?(?=case TYPE_ARR_NUM:)',code+'break;\n')

sub(r'bgColor = settings\.vkBgColorSelected;','bgColor = 0x3D7BFF;')
sub(r'bgColor = settings\.vkBgColor;','bgColor = 0x2B2D35;')
sub(r'fgColor = settings\.vkFgColorSelected;','fgColor = 0xFFFFFF;')
sub(r'fgColor = settings\.vkFgColor;','fgColor = "A".equals(label) ? 0x6EE06E : "B".equals(label) ? 0xFF6B6B : "X".equals(label) ? 0x5CB8FF : "Y".equals(label) ? 0xFFD54A : 0xFFFFFF;')
sub(r'switch \(settings\.vkButtonShape\) \{',
r"switch (label.charAt(0) >= '\u2190' && label.charAt(0) <= '\u2199' ? RECT_SHAPE : OVAL_SHAPE) {")
open(p,'w',encoding='utf-8').write(s)
