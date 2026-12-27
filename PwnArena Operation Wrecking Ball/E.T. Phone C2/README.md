# Challenge 8: E.T. Phone C2

![Date](https://img.shields.io/badge/Date-26.12.2026-brightgreen.svg)  
![Value](https://img.shields.io/badge/Value-300-blue.svg) 

## Description 

NOTE: Flag format is pwn{ip:port}

Our lead from the previous challenge: [Do Roses Leak Their Email?](https://github.com/BaadMaro/CTF/tree/main/PwnArena%20Operation%20Wrecking%20Ball/Do%20Roses%20Leak%20Their%20Email%3F)

- GitHub repository https://github.com/Whiterose881/vault
- Malware executable from challenge [Nice to Meet You operator](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/Nice%20to%20Meet%20You%20operator): [hivebeacon.zip](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/E.T.%20Phone%20C2/hivebeacon.zip) password `babyghost1`

## Detailed solution 

NOTE: AI-assisted reverse engineering using `Claude` with unpacking issue fixes, renaming and code analysis

Checking files and Git history of the repository [vault](https://github.com/Whiterose881/vault) shows only two IP addresses: 127.0.0.1 and 0.0.0.0 which are not the ones needed.

The project is a port-knocking gate; it could be a clue.

Now let's go back to our executable 

```
file HiveBeacon.exe
```

```
HiveBeacon.exe: PE32+ executable (GUI) x86-64, for MS Windows, 3 sections
```

I started by loading the exe to Ghidra but it wasn't able to decompile which could mean that the exe is packed.

I pointed it to `Claude` to check for that and it guided me to a patch to fix the section names back to UPX

[fix_sections.py](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/E.T.%20Phone%20C2/fix_sections.py)
```py
import sys,hashlib
d=bytearray(open(sys.argv[1],'rb').read())
assert hashlib.sha256(d).hexdigest()=='d38fcfa23d9bca990f2acc2f16f38738d1b03f72634d3f7ab808d1989e6d7366','not the original file'
d[0x210:0x218]=b'UPX0\0\0\0\0'; d[0x238:0x240]=b'UPX1\0\0\0\0'
open(sys.argv[2],'wb').write(d); print('patched',len(d))
```

```
python3 fix_sections.py HiveBeacon.exe fixed.exe
```

Now let's unpack it using UPX

```
upx -d fixed.exe -o u.exe
```

```
                       Ultimate Packer for eXecutables
                          Copyright (C) 1996 - 2026
UPX 5.3.1       Markus Oberhumer, Laszlo Molnar & John Reiser   Nov 26th 2026

        File size         Ratio      Format      Name
   --------------------   ------   -----------   -----------
    123392 <-     59904   48.55%    win64/pe     u.exe

Unpacked 1 file.

```

I did some AI-assisted reverse engineering to check for interesting stuff

- main function is FUN_140003010
```c

/* WARNING: Function: __security_check_cookie replaced with injection: security_check_cookie */

undefined8 FUN_140003010(void)

{
  bool bVar1;
  bool bVar2;
  int iVar3;
  undefined8 uVar4;
  size_t sVar5;
  undefined1 (*pauVar6) [16];
  uint uVar7;
  ulonglong uVar8;
  longlong lVar9;
  undefined8 *puVar10;
  undefined1 *puVar11;
  char *pcVar12;
  undefined *puVar13;
  undefined4 uVar14;
  undefined1 auVar15 [12];
  undefined1 auVar16 [16];
  uint uVar17;
  undefined1 auVar18 [12];
  undefined1 auVar19 [16];
  undefined1 auVar20 [16];
  undefined1 auStackY_3a8 [32];
  uint local_368 [2];
  char local_360 [4];
  char cStack_35c;
  char cStack_35b;
  char cStack_35a;
  char cStack_359;
  char cStack_358;
  char cStack_357;
  char cStack_356;
  char cStack_355;
  char cStack_354;
  char cStack_353;
  char cStack_352;
  char cStack_351;
  char local_350;
  char cStack_34f;
  char cStack_34e;
  char cStack_34d;
  char cStack_34c;
  char cStack_34b;
  char cStack_34a;
  char cStack_349;
  char cStack_348;
  char cStack_347;
  char cStack_346;
  char cStack_345;
  char cStack_344;
  char cStack_343;
  char cStack_342;
  char cStack_341;
  undefined1 local_340 [40];
  char local_318 [256];
  char local_218 [256];
  undefined8 local_118 [32];
  ulonglong local_18;
  
  local_18 = DAT_14001d000 ^ (ulonglong)auStackY_3a8;
  uVar4 = FUN_140001d80();
  if ((int)uVar4 == 0) {
    return 0;
  }
  uVar4 = FUN_140002e30();
  if ((int)uVar4 == 0) {
    return 0;
  }
  bVar1 = true;
  local_368[0] = 0x100;
  iVar3 = (**(code **)(DAT_14001ed88 + 0x80))(1,local_318,local_368);
  if (iVar3 == 0) {
    return 0;
  }
  uVar8 = 0;
  if (local_368[0] != 0) {
    do {
      if ((byte)(local_318[uVar8] + 0x9fU) < 0x1a) {
        local_318[uVar8] = local_318[uVar8] + -0x20;
      }
      uVar7 = (int)uVar8 + 1;
      uVar8 = (ulonglong)uVar7;
    } while (uVar7 < local_368[0]);
  }
  sVar5 = strlen(local_318);
  uVar7 = FUN_140002d00(local_318,(int)sVar5,local_360);
  if (uVar7 == 0) {
LAB_1400030fd:
    bVar2 = false;
  }
  else {
    uVar17 = CONCAT13(-(local_360[3] == -0x66),
                      CONCAT12(-(local_360[2] == -0x19),
                               CONCAT11(-(local_360[1] == -0x16),-(local_360[0] == '\x1c'))));
    auVar18._0_8_ =
         CONCAT17(-(cStack_359 == -0x5e),
                  CONCAT16(-(cStack_35a == -0x2e),
                           CONCAT15(-(cStack_35b == -0x1d),CONCAT14(-(cStack_35c == '#'),uVar17))));
    auVar18[8] = -(cStack_358 == -0xf);
    auVar18[9] = -(cStack_357 == 'd');
    auVar18[10] = -(cStack_356 == 'l');
    auVar18[0xb] = -(cStack_355 == -100);
    auVar19[0xc] = -(cStack_354 == '@');
    auVar19._0_12_ = auVar18;
    auVar19[0xd] = -(cStack_353 == 'q');
    auVar19[0xe] = -(cStack_352 == -0x7a);
    auVar19[0xf] = -(cStack_351 == -0x5a);
    uVar7 = CONCAT13(-(cStack_34d == '!'),
                     CONCAT12(-(cStack_34e == -0x25),
                              CONCAT11(-(cStack_34f == 'k'),-(local_350 == -0x6c))));
    auVar15._0_8_ =
         CONCAT17(-(cStack_349 == '\x03'),
                  CONCAT16(-(cStack_34a == 'T'),
                           CONCAT15(-(cStack_34b == '$'),CONCAT14(-(cStack_34c == -0x78),uVar7))));
    auVar15[8] = -(cStack_348 == -0x73);
    auVar15[9] = -(cStack_347 == -0x7b);
    auVar15[10] = -(cStack_346 == '<');
    auVar15[0xb] = -(cStack_345 == -0x39);
    auVar16[0xc] = -(cStack_344 == -0x66);
    auVar16._0_12_ = auVar15;
    auVar16[0xd] = -(cStack_343 == -0x5e);
    auVar16[0xe] = -(cStack_342 == 'W');
    auVar16[0xf] = -(cStack_341 == '\x03');
    auVar20._0_4_ = uVar17 & uVar7;
    auVar20._4_4_ =
         (uint)((ulonglong)auVar18._0_8_ >> 0x20) & (uint)((ulonglong)auVar15._0_8_ >> 0x20);
    auVar20._8_4_ = auVar18._8_4_ & auVar15._8_4_;
    auVar20._12_4_ = auVar19._12_4_ & auVar16._12_4_;
    if ((ushort)((ushort)(SUB161(auVar20 >> 7,0) & 1) | (ushort)(SUB161(auVar20 >> 0xf,0) & 1) << 1
                 | (ushort)(SUB161(auVar20 >> 0x17,0) & 1) << 2 |
                 (ushort)(SUB161(auVar20 >> 0x1f,0) & 1) << 3 |
                 (ushort)(SUB161(auVar20 >> 0x27,0) & 1) << 4 |
                 (ushort)(SUB161(auVar20 >> 0x2f,0) & 1) << 5 |
                 (ushort)(SUB161(auVar20 >> 0x37,0) & 1) << 6 |
                 (ushort)(SUB161(auVar20 >> 0x3f,0) & 1) << 7 |
                 (ushort)(SUB161(auVar20 >> 0x47,0) & 1) << 8 |
                 (ushort)(SUB161(auVar20 >> 0x4f,0) & 1) << 9 |
                 (ushort)(SUB161(auVar20 >> 0x57,0) & 1) << 10 |
                 (ushort)(SUB161(auVar20 >> 0x5f,0) & 1) << 0xb |
                 (ushort)((byte)(auVar20._12_4_ >> 7) & 1) << 0xc |
                 (ushort)((byte)(auVar20._12_4_ >> 0xf) & 1) << 0xd |
                 (ushort)((byte)(auVar20._12_4_ >> 0x17) & 1) << 0xe |
                (ushort)(byte)(auVar20._12_4_ >> 0x1f) << 0xf) != 0xffff) goto LAB_1400030fd;
    bVar2 = true;
  }
  pcVar12 = local_360;
  for (lVar9 = 0x20; lVar9 != 0; lVar9 = lVar9 + -1) {
    *pcVar12 = '\0';
    pcVar12 = pcVar12 + 1;
  }
  if (!bVar2) {
    return 0;
  }
  local_368[0] = FUN_140001440();
  if (local_368[0] != 0) {
    return 0;
  }
  puVar11 = local_340;
  puVar13 = (undefined *)0x10;
  uVar7 = FUN_140002ba0(local_318,&DAT_140012490,0x10,puVar11);
  uVar14 = SUB84(puVar11,0);
  if ((uVar7 != 0) && (uVar4 = FUN_140002a30(local_340,(undefined8 *)local_360), (int)uVar4 != 0)) {
    uVar14 = 0x20;
    puVar13 = &DAT_1400124c0;
    uVar7 = FUN_140002920(local_340,(undefined8 *)local_360,&DAT_1400124c0,0x20,local_118,0x100,
                          local_368);
    if ((uVar7 != 0) && (local_368[0] - 1 < 0xff)) {
      uVar8 = (ulonglong)local_368[0];
      puVar13 = (undefined *)(ulonglong)local_368[0];
      FUN_1400110d0((undefined8 *)local_218,local_118,(ulonglong)puVar13);
      local_218[uVar8] = '\0';
      goto LAB_1400031cc;
    }
  }
  bVar1 = false;
LAB_1400031cc:
  puVar10 = local_118;
  for (lVar9 = 0x100; lVar9 != 0; lVar9 = lVar9 + -1) {
    *(undefined1 *)puVar10 = 0;
    puVar10 = (undefined8 *)((longlong)puVar10 + 1);
  }
  puVar11 = local_340;
  for (lVar9 = 0x20; lVar9 != 0; lVar9 = lVar9 + -1) {
    *puVar11 = 0;
    puVar11 = puVar11 + 1;
  }
  pcVar12 = local_360;
  for (lVar9 = 0x10; lVar9 != 0; lVar9 = lVar9 + -1) {
    *pcVar12 = '\0';
    pcVar12 = pcVar12 + 1;
  }
  if (bVar1) {
    uVar4 = 0x3a;
    pauVar6 = FUN_140004290((undefined1 (*) [16])local_218,0x3a);
    if (pauVar6 != (undefined1 (*) [16])0x0) {
      (*pauVar6)[0] = 0;
      uVar7 = FUN_1400073b0((longlong)(*pauVar6 + 1),uVar4,puVar13,uVar14);
      if (uVar7 - 1 < 0xffff) {
        FUN_140002530(local_218,(ushort)uVar7);
        FUN_140002440(local_218);
      }
    }
  }
  return 0;
}
```


- renaming:
```
FUN_140001d80	resolve_apis
FUN_140002e30	load_bcrypt
FUN_140002d00	sha256
FUN_140001440	detect_debugger_vm
FUN_140002ba0	derive_key
FUN_140002a30	derive_iv
FUN_140002920	aes_decrypt
FUN_140002530	tcp_knock
FUN_140002440	icmp_knock
local_318	hostname
local_218	ip_string
```

some odd parts:
 - `(**(code **)(DAT_14001ed88 + 0x80))(1, ...)` is GetComputerNameExA, called through the pointer table.
- The loop adding -0x20 uppercases the hostname.
- The long CONCAT and auVar block is only a 32-byte comparison of the hostname's hash with the stored one.
- 0x3a is ':', used to split ip:port.
- FUN_1400073b0 turns the port text into a number.

This is the part that decrypts the ip:port. It comes right after the FUN_140001440() check:

```c
puVar11 = local_340;
puVar13 = (undefined *)0x10;
// 1. key = SHA256(hostname + salt)
uVar7 = FUN_140002ba0(local_318,&DAT_140012490,0x10,puVar11);
uVar14 = SUB84(puVar11,0);
// 2. iv = first 16 bytes of SHA256(key)
if ((uVar7 != 0) && (uVar4 = FUN_140002a30(local_340,(undefined8 *)local_360), (int)uVar4 != 0)) {
    uVar14 = 0x20;
    puVar13 = &DAT_1400124c0;
    // 3. AES-256-CBC decrypt
    uVar7 = FUN_140002920(local_340,(undefined8 *)local_360,&DAT_1400124c0,0x20,local_118,0x100,
                          local_368);
    if ((uVar7 != 0) && (local_368[0] - 1 < 0xff)) {
      // 4. copy the plaintext and end the string
      uVar8 = (ulonglong)local_368[0];
      puVar13 = (undefined *)(ulonglong)local_368[0];
      FUN_1400110d0((undefined8 *)local_218,local_118,(ulonglong)puVar13);
      local_218[uVar8] = '\0';
```

```
local_318	Uppercased hostname
DAT_140012490	16-byte salt
local_340	AES key (32 bytes)
local_360	IV (this buffer held the hostname hash earlier)
DAT_1400124c0	Encrypted ip:port (32 bytes)
local_118	Decrypted output
local_218	Final string, 162.243.90.43:44344
```

The decryption steps:

- It takes the computer's DNS hostname, uppercases it, and compares its SHA-256 to `1ceae79a23e3d2a2f1646c9c407186a6946bdb21882454038d853cc79aa25703`. On any other machine it does nothing.
- The AES-256 key is `SHA256(HOSTNAME + salt)`, with salt `c41d7a2e9b6f3d08e5a1c7b2f0946d3e`. The IV is the first 16 bytes of `SHA256(key)`.
- The encrypted `ip:port` is 32 bytes at RVA `0x124c0` in the unpacked file.

Now we need the computer's DNS hostname to complete the decryption. 

In the challenge [Special Delivery](https://github.com/BaadMaro/CTF/tree/main/PwnArena%20Operation%20Wrecking%20Ball/Special%20Delivery), after getting admin access and `/builds` messages, we can see the machine name 

<img width="197" height="37" alt="image" src="https://github.com/user-attachments/assets/47c09d33-e831-4309-af74-fcd29037188c" />

It's `MALDEV-MACHINE`.

I asked Claude to port the decryption mechanism to a Python script to simplify the process

[decrypt.py](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/E.T.%20Phone%20C2/decrypt.py)
```py
import sys, hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

CHECK = bytes.fromhex("1ceae79a23e3d2a2f1646c9c407186a6946bdb21882454038d853cc79aa25703")
SALT = bytes.fromhex("c41d7a2e9b6f3d08e5a1c7b2f0946d3e")
BLOB = bytes.fromhex("d812f02fdede8cc54522fc870b2d2cb81654e6b64502bdd4019b98a175705696")

for name in sys.argv[1:]:
    host = name.upper().encode()
    if hashlib.sha256(host).digest() != CHECK:
        print(f"{name}: not the target host")
        continue
    key = hashlib.sha256(host + SALT).digest()
    iv = hashlib.sha256(key).digest()[:16]
    d = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
    plain = d.update(BLOB) + d.finalize()
    print(f"{name}: {plain[:-plain[-1]].decode()}")
```

```
python3 decrypt.py MALDEV-MACHINE
```

```
MALDEV-MACHINE: 162.243.90.43:44344
```

## Flag

```
pwn{162.243.90.43:44344}
```

## Lead for next challenge

- 162.243.90.43:44344
