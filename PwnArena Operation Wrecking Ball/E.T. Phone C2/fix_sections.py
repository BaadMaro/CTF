import sys,hashlib
d=bytearray(open(sys.argv[1],'rb').read())
assert hashlib.sha256(d).hexdigest()=='d38fcfa23d9bca990f2acc2f16f38738d1b03f72634d3f7ab808d1989e6d7366','not the original file'
d[0x210:0x218]=b'UPX0\0\0\0\0'; d[0x238:0x240]=b'UPX1\0\0\0\0'
open(sys.argv[2],'wb').write(d); print('patched',len(d))
