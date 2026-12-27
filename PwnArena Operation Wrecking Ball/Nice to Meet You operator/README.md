# Challenge 6: Nice to Meet You operator

![Date](https://img.shields.io/badge/Date-26.12.2026-brightgreen.svg)  
![Value](https://img.shields.io/badge/Value-150-blue.svg) 


## Description 

NOTE: Flag format is pwn{username}

Our lead from the previous challenge: ZIP file with password `babyghost1` [hivebeacon.zip](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/Nice%20to%20Meet%20You%20operator/hivebeacon.zip)

## Detailed solution 

After extracting the ZIP file we got a windows executable

```
file HiveBeacon.exe
```

```
HiveBeacon.exe: PE32+ executable (GUI) x86-64, for MS Windows, 3 sections
```

I started by checking file strings

```
strings HiveBeacon.exe
```

```
!This program cannot be run in DOS mode.
lRich
.text
.data
.rsrc
RSDS^Z
C:\Users\Whiterose881\source\repos\HiveBeacon\HiveBeacon\x64\Release\HiveBeacon.pdb

...
```

We have a Windows path `C:\Users\Whiterose881\source\repos\HiveBeacon\HiveBeacon\x64\Release\HiveBeacon.pdb` with the username `Whiterose881`

Also confirmed in Ghidra 

<img width="1119" height="193" alt="image" src="https://github.com/user-attachments/assets/df8392ec-9d49-4bc3-8f71-cb58d1fd9870" />

<img width="2559" height="561" alt="image" src="https://github.com/user-attachments/assets/2079d8af-20c4-405a-8ed3-6be6f5d89736" />

## Flag

```   
pwn{Whiterose881}
```

## Lead for next challenge

- Username : `Whiterose881`
- `C:\Users\Whiterose881\source\repos\` : Visual Studio commonly uses this as its default `Git` repository and project location.
