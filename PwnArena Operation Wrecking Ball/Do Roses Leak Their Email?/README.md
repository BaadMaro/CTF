# Challenge 7: Do Roses Leak Their Email?

![Date](https://img.shields.io/badge/Date-26.12.2026-brightgreen.svg)  
![Value](https://img.shields.io/badge/Value-150-blue.svg) 


## Description 

NOTE: Flag format is pwn{email}

Our lead from the previous challenge: [Nice to Meet You operator](https://github.com/BaadMaro/CTF/tree/main/PwnArena%20Operation%20Wrecking%20Ball/Nice%20to%20Meet%20You%20operator)

- Username: `Whiterose881`
- `C:\Users\Whiterose881\source\repos\` : Visual Studio commonly uses this as its default `Git` repository and project location.

## Detailed solution 

As the path `C:\Users\Whiterose881\source\repos\` could be used for `Git` repositories, we can first start by checking the GitHub account of `Whiterose881`

https://github.com/Whiterose881

<img width="1124" height="578" alt="image" src="https://github.com/user-attachments/assets/86ec603f-24d9-4bde-8e1b-9cf6c54add68" />

We got the GitHub account of `Whiterose881` with a repository [vault](https://github.com/Whiterose881/vault) 

Note that the GitHub account uses the same avatar as the GhostTalk platform [Check image/source files](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/Special%20Delivery/README.md)

<img width="125" height="89" alt="image" src="https://github.com/user-attachments/assets/108310be-1c04-4bb8-a9ab-4554604e86f8" />

I cloned the repository https://github.com/Whiterose881/vault and started to check the Git logs and files

```
git clone https://github.com/Whiterose881/vault
```

```
git log -p
```

We have the full history with changes and who committed them

<img width="680" height="357" alt="image" src="https://github.com/user-attachments/assets/9064bc67-3896-4ad6-9db4-bf0e2c390a00" />

Now let's filter Git log to show only the users 

```
git log --format="%an <%ae>"
```

```
Whiterose <86237279+Whiterose881@users.noreply.github.com>
Whiterose <86237279+Whiterose881@users.noreply.github.com>
Whiterose <86237279+Whiterose881@users.noreply.github.com>
Vincent Moss <Vincent.Moss@ghostpro.to>
Vincent Moss <Vincent.Moss@ghostpro.to>
Whiterose <86237279+Whiterose881@users.noreply.github.com>
```

We have a leaked email with the name `Vincent Moss`: `Vincent.Moss@ghostpro.to`

## Flag

```
pwn{Vincent.Moss@ghostpro.to}
```

## Lead for next challenge

- GitHub repository https://github.com/Whiterose881/vault
- Malware executable from challenge [Nice to Meet You operator](https://github.com/BaadMaro/CTF/blob/main/PwnArena%20Operation%20Wrecking%20Ball/Nice%20to%20Meet%20You%20operator)
