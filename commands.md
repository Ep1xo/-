**********************
Windows PowerShell transcript start
Start time: 20261221194157
Username: DESKTOP-3B83T12\Ivan
RunAs User: DESKTOP-3B83T12\Ivan
Configuration Name: 
Machine: DESKTOP-3B83T12 (Microsoft Windows NT 10.0.26200.0)
Host Application: C:\WINDOWS\System32\WindowsPowerShell\v1.0\powershell.exe -noexit -command try { . "c:\Users\Ivan\AppData\Local\Programs\Microsoft VS Code\6a44c352bd\resources\app\out\vs\workbench\contrib\terminal\common\scripts\shellIntegration.ps1" } catch {}
Process ID: 3460
PSVersion: 5.1.26100.9711
PSEdition: Desktop
PSCompatibleVersions: 1.0, 2.0, 3.0, 4.0, 5.0, 5.1.26100.9711
BuildVersion: 10.0.26100.9711
CLRVersion: 4.0.30319.42000
WSManStackVersion: 3.0
PSRemotingProtocolVersion: 2.3
SerializationVersion: 1.1.0.1
**********************
Transcript started, output file is .\commands.md
]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker --version
Docker version 29.10.2, build 57d3ebd
]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker info
    Version:  v0.2.32
    Path:     C:\Program Files\Docker\cli-plugins\docker-extension.exe
  init: Creates Docker-related starter files for your project (Docker Inc.)
    Version:  v1.4.1
    Path:     C:\Program Files\Docker\cli-plugins\docker-init.exe
  mcp: Docker MCP Plugin (Docker Inc.)
    Version:  v0.44.3
    Path:     C:\Program Files\Docker\cli-plugins\docker-mcp.exe
  model: Docker Model Runner (Docker Inc.)
    Version:  v1.2.11
    Path:     C:\Program Files\Docker\cli-plugins\docker-model.exe
  offload: Docker Offload (Docker Inc.)
    Version:  v0.8.10
    Path:     C:\Program Files\Docker\cli-plugins\docker-offload.exe
  pass: Docker Pass Secrets Manager Plugin (beta) (Docker Inc.)
    Version:  v0.4.2
    Path:     C:\Program Files\Docker\cli-plugins\docker-pass.exe
  sandbox: "docker sandbox" is deprecated, use Docker Sandboxes instead (Docker Inc.)
    Version:  v0.13.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-sandbox.exe
  scout: Docker Scout (Docker Inc.)
    Version:  v1.28.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-scout.exe

Server:
failed to connect to the docker API at npipe:////./pipe/dockerDesktopLinuxEngine; check if the path is correct and if the daemon is running: open //./pipe/dockerDesk
topLinuxEngine: The system cannot find the file specified.
]633;D;1]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker run -d -p 8080:80 --name ivan-webserver httpd:2.4
failed to connect to the docker API at npipe:////./pipe/dockerDesktopLinuxEngine; check if the path is correct and if the daemon is running: open //./pipe/dockerDesk
topLinuxEngine: The system cannot find the file specified.
]633;D;1]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker info
 Firewall Backend: iptables
]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker run -d -p 8080:80 --name ivan-webserver httpd:2.4

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker ps

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>curl.exe -i http://localhost:8080

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker run -d --name ivan-database -e MYSQL_ROOT_PASSWORD=lab2pass mysql:8.4

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker ps

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker logs ivan-database

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker run -it --name ivan-os almalinux:9 /bin/bash

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker run -d --name ivan-os-d almalinux:9 sleep infinity

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker exec -it ivan-os-d /bin/bash

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker ps

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker ps -a

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker inspect ivan-webserver

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker inspect --format '{{.State.Status}} {{.Config.Image}}' ivan-webserver

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker images

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker stop ivan-webserver ivan-database ivan-os-d

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker ps -a

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker rm -v ivan-webserver ivan-database ivan-os ivan-os-d

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
]633;D]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> 
PS : Cannot find a process with the name "C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2>". 
Verify the process name and call the cmdlet again.
At line:1 char:1
+ PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнериза ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : ObjectNotFound: (C:\Users\Ivan\u...неризації\Lab2>:String) [Get-Process], 
ProcessCommandException
    + FullyQualifiedErrorId : NoProcessFoundForGivenName,Microsoft.PowerShell.Commands.GetProcessCommand
PS : Cannot find a process with the name "C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2>". Verify the process name and call the cmdlet
again.
At line:1 char:1
+ PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнериза ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : ObjectNotFound: (C:\Users\Ivan\u...неризації\Lab2>:String) [Get-Process], ProcessCommandException
    + FullyQualifiedErrorId : NoProcessFoundForGivenName,Microsoft.PowerShell.Commands.GetProcessCommand

]633;D;1]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker rm -v ivan-webserver ivan-database ivan-os ivan-os-d

]633;D;1]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker rmi httpd:2.4 mysql:8.4 almalinux:9

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker ps -a

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>docker images

]633;D;0]633;A]633;P;Cwd=C:\x5cUsers\x5cIvan\x5cuni\x5c5_semester\x5cСистеми_віртуалізації_та_контейнеризації\x5cLab2PS C:\Users\Ivan\uni\5_semester\Системи_віртуалізації_та_контейнеризації\Lab2> ]633;B
PS>Stop-Transcript
**********************
Windows PowerShell transcript end
End time: 20261221195508
**********************
