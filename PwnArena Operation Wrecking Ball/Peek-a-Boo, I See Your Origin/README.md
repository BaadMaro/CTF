# Challenge Name: Peek-a-Boo, I See Your Origin

![Date](https://img.shields.io/badge/Date-26.12.2026-brightgreen.svg)  
![Value](https://img.shields.io/badge/Value-100-blue.svg)  

## Description

- Entrypoint: http://kuwtts5woapj65kx2ioroqfbc4lkqf4ynpe4w6xoyz7tcndva2quwcad.onion/

Files:
- Web static pages (challenge page is offline): [static-files.zip](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/Peek-a-Boo%2C%20I%20See%20Your%20Origin/static-files.zip)
- PDF file: [ghost-protocol-brief.pdf](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/Peek-a-Boo%2C%20I%20See%20Your%20Origin/ghost-protocol-brief.pdf)

## Detailed solution

We have an onion website. I started by loading the website using Tor Browser

http://kuwtts5woapj65kx2ioroqfbc4lkqf4ynpe4w6xoyz7tcndva2quwcad.onion/

<img width="1268" height="697" alt="image" src="https://github.com/user-attachments/assets/21b6e9d3-989a-4695-912f-d0ed99d3f9ff" />

We have multiple static pages. The interesting one is `/recruitment.html`, which contains a PDF file 

http://kuwtts5woapj65kx2ioroqfbc4lkqf4ynpe4w6xoyz7tcndva2quwcad.onion/brief/ghost-protocol-brief.pdf

<img width="1269" height="699" alt="image" src="https://github.com/user-attachments/assets/5960b235-7388-497f-bb82-2f2c73072684" /> 

[ghost-protocol-brief.pdf](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/Peek-a-Boo%2C%20I%20See%20Your%20Origin/ghost-protocol-brief.pdf)

<img width="524" height="592" alt="image" src="https://github.com/user-attachments/assets/f2d26ab6-4bc3-4c16-9d70-e3fb9ddd87ad" />

The first check shows a normal PDF file with no hidden text. Let's check the metadata

```
exiftool -a ghost-protocol-brief.pdf
```

```

ExifTool Version Number         : 12.76
File Name                       : ghost-protocol-brief.pdf
Directory                       : .
File Size                       : 6.8 kB
File Modification Date/Time     : 2026:12:25 21:19:21+00:00
File Access Date/Time           : 2026:12:26 00:20:17+00:00
File Inode Change Date/Time     : 2026:12:26 00:20:13+00:00
File Permissions                : -rw-r--r--
File Type                       : PDF
File Type Extension             : pdf
MIME Type                       : application/pdf
PDF Version                     : 1.3
Linearized                      : No
Author                          : GHOST
Creator                         : Chromium
Producer                        : Skia/PDF m124
Title                           : Operational Brief
Page Mode                       : UseNone
Page Count                      : 1
```

```
strings ghost-protocol-brief.pdf
```
```
%PDF-1.3
1 0 obj
<< /AF [ 3 0 R ] /Names << /EmbeddedFiles 4 0 R >> /PageMode /UseNone /Pages 5 0 R /Type /Catalog >>
endobj
2 0 obj
<< /Author (GHOST) /Creator (Chromium) /Producer (Skia/PDF m124) /Title (Operational Brief) >>
endobj
3 0 obj
<< /AFRelationship /Unspecified /Desc (thumbnail) /EF << /F 6 0 R /UF 6 0 R >> /F (thumb.jpg) /Type /Filespec /UF (thumb.jpg) >>
endobj

...
```

As we can see in the file strings, we have an attachement called `thumb.jpg`. I'll use pdfdetach to extract it.

```
 pdfdetach -list ghost-protocol-brief.pdf
1 embedded files
1: thumb.jpg
```

```
pdfdetach ghost-protocol-brief.pdf -saveall
```

Let's check the image metadata

```
exiftool -a thumb.jpg
```

```
ExifTool Version Number         : 12.76
File Name                       : thumb.jpg
Directory                       : .
File Size                       : 2.9 kB
File Modification Date/Time     : 2026:12:26 04:20:37+00:00
File Access Date/Time           : 2026:12:26 04:21:08+00:00
File Inode Change Date/Time     : 2026:12:26 04:20:37+00:00
File Permissions                : -rw-r--r--
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
JFIF Version                    : 1.01
Resolution Unit                 : None
X Resolution                    : 1
Y Resolution                    : 1
Exif Byte Order                 : Big-endian (Motorola, MM)
Image Description               : GHOST asset export (internal)
Make                            : GhostCMS 1.4
Software                        : GhostCMS 1.4 asset-pipeline
User Comment                    : origin=162.243.72.135 svc=messaging src=pwn{1ff7a378bce0ba454a6763b9dcea270e}
Image Width                     : 96
Image Height                    : 96
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
Image Size                      : 96x96
Megapixels                      : 0.009
```

In the User comment field, we have a comment containing the flag and a lead for the next challenge

```
User Comment                    : origin=162.243.72.135 svc=messaging src=pwn{1ff7a378bce0ba454a6763b9dcea270e}
```

## Flag

```
pwn{1ff7a378bce0ba454a6763b9dcea270e}
```

## Lead for next challenge

```
origin=162.243.72.135 svc=messaging
```
