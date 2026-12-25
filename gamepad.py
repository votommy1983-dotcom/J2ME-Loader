import re
p='app/src/main/java/javax/microedition/lcdui/keyboard/VirtualKeyboard.java'
s=open(p,encoding='utf-8').read()

def sub(pat,new):
    global s
    s,n=re.subn(pat,lambda m:new,s,flags=re.S)
    assert n==1,(pat,n)

sub(r'keypad\[KEY_FIRE\] = new VirtualKey\(Canvas\.KEY_FIRE, "F"\);',
    'keypad[KEY_FIRE] = new VirtualKey(Canvas.KEY_FIRE, "A");')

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
NUM6 D EXT_NORTH 0
FIRE NUM6 EXT_WEST 1
NUM5 NUM6 EXT_NORTH 1
NUM2 FIRE EXT_NORTH 0
NUM1 NUM2 EXT_WEST 1
NUM3 NUM2 EXT_NORTH 1
NUM7 NUM1 EXT_NORTH 1
NUM9 NUM5 EXT_NORTH 1
SOFT_RIGHT NUM9 EXT_NORTH 1
NUM0 SCREEN INT_SOUTH 1
STAR NUM0 EXT_WEST 1
POUND NUM0 EXT_EAST 1
NUM4 SCREEN INT_NORTH 0
NUM8 SCREEN INT_NORTH 0
A SCREEN INT_NORTH 0
B SCREEN INT_NORTH 0
MENU SCREEN INT_NORTH 0'''
code='default:\nArrays.fill(keyScales, 1.0f);\n'
for line in L.split('\n'):
    k,o,m,v=line.split()
    o=o if o=='SCREEN' else 'KEY_'+o
    code+=f'setSnap(KEY_{k}, {o}, RectSnap.{m}, {"true" if v=="1" else "false"});\n'
sub(r'default:\s*Arrays\.fill\(keyScales, 1\.0f\);.*?(?=case TYPE_ARR_NUM:)',code+'break;\n')

paint=r'''void paint(CanvasWrapper g) {
int a = (opaque || layoutEditMode != LAYOUT_EOF ? 0xFF : settings.vkAlpha) << 24;
boolean arrow = label.charAt(0) >= '\u2190' && label.charAt(0) <= '\u2199';
int face = "A".equals(label) ? 0x1E8E3E : "5".equals(label) ? 0xC5221F
 : "1".equals(label) ? 0x1967D2 : "3".equals(label) ? 0xB77900 : 0x2B2D35;
float d = Math.min(rect.width(), rect.height()) * 0.09f;
float dx = 0, dy = 0;
if (selected) {
 dy = d * 0.7f;
 if (arrow && keyCode == Canvas.KEY_LEFT) dx = -d;
 if (arrow && keyCode == Canvas.KEY_RIGHT) dx = d;
 if (arrow && keyCode == Canvas.KEY_UP) dy = -d;
 if (arrow && keyCode == Canvas.KEY_DOWN) dy = d;
}
RectF base = new RectF(rect);
base.inset(d, d);
base.offset(0, d);
RectF top = new RectF(rect);
top.inset(d, d);
top.offset(dx, dy);
g.setFillColor(a | 0x08090C);
if (arrow) g.fillRoundRect(base, corners, corners); else g.fillArc(base, 0, 360);
g.setFillColor(a | (selected ? 0x3D7BFF : face));
g.setDrawColor(a | 0x9AA0AD);
g.setTextColor(a | 0xFFFFFF);
if (arrow) { g.fillRoundRect(top, corners, corners); g.drawRoundRect(top, corners, corners); }
else { g.fillArc(top, 0, 360); g.drawArc(top, 0, 360); }
g.drawString(label, top.centerX(), top.centerY());
}'''
sub(r'void paint\(CanvasWrapper g\) \{\s*int bgColor;.*?g\.drawString\(label, rect\.centerX\(\), rect\.centerY\(\)\);\s*\}',paint)
open(p,'w',encoding='utf-8').write(s)
