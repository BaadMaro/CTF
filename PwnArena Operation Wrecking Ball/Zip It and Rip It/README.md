# Challenge 5: Zip It and Rip It

![Date](https://img.shields.io/badge/Date-26.12.2026-brightgreen.svg)  
![Value](https://img.shields.io/badge/Value-100-blue.svg) 


## Description 

NOTE: Flag format is pwn{password}

Our lead from the previous challenge [Special Delivery](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/Special%20Delivery/README.md) 

<img width="897" height="742" alt="image" src="https://github.com/user-attachments/assets/5e51507e-4da8-4703-ba37-88a87de081bf" />

ZIP file [hivebeacon.zip](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/Zip%20It%20and%20Rip%20It/hivebeacon.zip)

## Detailed solution 

We have a ZIP with a password 

```
zipinfo hivebeacon.zip
Archive:  hivebeacon.zip
Zip file size: 57344 bytes, number of entries: 1
-rwxr-xr-x  3.0 unx    59904 BX defN 26-Dec-23 19:31 HiveBeacon.exe
1 file, 59904 bytes uncompressed, 57138 bytes compressed:  4.6%
```

I used zip2john to get the hash

```
zip2john hivebeacon.zip
```

```
ver 2.0 efh 5455 efh 7875 hivebeacon.zip/HiveBeacon.exe PKZIP Encr: TS_chk, cmplen=57150, decmplen=59904, crc=8B54F916 ts=9BE5 cs=9be5 type=8
hivebeacon.zip/HiveBeacon.exe:$pkzip$1*1*2*0..............
```

I removed the file parts from the hash to use it with `hashcat` 

```
hashcat -m 17200 hash.txt rockyou.txt
```

```
aabbabd645196afa1278c3c28a5a4adcb7377718fe9cd358e94e7d80be688f288699eeb86a15e3e49d2e19a6be33c67a35afb816fea3ddb*$/pkzip$:babyghost1


Session..........: hashcat
Status...........: Cracked
Hash.Mode........: 17200 (PKZIP (Compressed))
Hash.Target......: $pkzip$1*1*2*0*df3e*ea00*8b54f916*0*48*8*df3e*9be5*...pkzip$
Time.Started.....: Sat Dec 26 07:31:16 2026 (3 secs)
Time.Estimated...: Sat Dec 26 07:31:19 2026 (0 secs)
Kernel.Feature...: Pure Kernel (password length 0-256 bytes)
Guess.Base.......: File (..\tools\rockyou.txt)
Guess.Queue......: 1/1 (100.00%)
Speed.#01........:  3899.9 kH/s (12.17ms) @ Accel:29 Loops:1 Thr:32 Vec:1
Recovered........: 1/1 (100.00%) Digests (total), 1/1 (100.00%) Digests (new)
Progress.........: 9873920/14344384 (68.83%)
Rejected.........: 0/9873920 (0.00%)
Restore.Point....: 9836800/14344384 (68.58%)
Restore.Sub.#01..: Salt:0 Amplifier:0-1 Iteration:0-1
Candidate.Engine.: Device Generator
Candidates.#01...: babygrills2 -> b021339
Hardware.Mon.#01.: Temp: 60c Util:100% Core:1920MHz Mem:7000MHz Bus:8

Started: Sat Dec 26 07:30:31 2026
Stopped: Sat Dec 26 07:31:20 2026
```

The Hash was cracked. The password is `babyghost1`

## Flag 

```
pwn{babyghost1}
```

## Lead for next challenge

ZIP file [hivebeacon.zip](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/Zip%20It%20and%20Rip%20It/hivebeacon.zip) + the ZIP password `babyghost1`
