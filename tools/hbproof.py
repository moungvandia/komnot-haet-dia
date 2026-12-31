import ctypes as C,ctypes.util
from fontTools.ttLib import TTFont
hb=C.CDLL(ctypes.util.find_library('harfbuzz')); P=C.c_void_p; U=C.c_uint; I=C.c_int
def fn(n,r,*a):
 f=getattr(hb,n);f.restype=r;f.argtypes=a;return f
blob=fn('hb_blob_create_from_file',P,C.c_char_p);face=fn('hb_face_create',P,P,U);font=fn('hb_font_create',P,P);ot=fn('hb_ot_font_set_funcs',None,P)
buf=fn('hb_buffer_create',P);add=fn('hb_buffer_add_utf8',None,P,C.c_char_p,I,U,I);guess=fn('hb_buffer_guess_segment_properties',None,P);shape=fn('hb_shape',None,P,P,P,U);destroy=fn('hb_buffer_destroy',None,P)
getlang=fn('hb_language_from_string',P,C.c_char_p,I);setlang=fn('hb_buffer_set_language',None,P,P)
class Info(C.Structure):_fields_=[('gid',U),('mask',U),('cluster',U),('v1',U),('v2',U)]
class Pos(C.Structure):_fields_=[('xa',I),('ya',I),('xo',I),('yo',I),('var',U)]
getinfo=fn('hb_buffer_get_glyph_infos',C.POINTER(Info),P,C.POINTER(U));getpos=fn('hb_buffer_get_glyph_positions',C.POINTER(Pos),P,C.POINTER(U))
def setup(p):
 f=font(face(blob(str(p).encode()),0));ot(f);return f,TTFont(p).getGlyphOrder()
def render(F,s,lang=None):
 f,names=F;b=buf();t=s.encode();add(b,t,len(t),0,len(t));guess(b)
 if lang:setlang(b,getlang(lang.encode(),-1))
 shape(f,b,None,0);n=U();i=getinfo(b,C.byref(n));p=getpos(b,C.byref(n));out=[(names[i[k].gid],p[k].xa,p[k].ya,p[k].xo,p[k].yo) for k in range(n.value)];destroy(b);return out
