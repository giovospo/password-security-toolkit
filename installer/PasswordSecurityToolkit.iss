; Instalador de Password Security Toolkit 2.0.0
#define MyAppName "Password Security Toolkit"
#define MyAppVersion "2.0.0"
#define MyAppExeName "PasswordSecurityToolkit.exe"

[Setup]
AppId={{B0EAE173-16A2-47A9-B4D3-9D733C5F62A8}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher=Ing. Giovanni Ospina Osorio
DefaultDirName={localappdata}\Programs\PasswordSecurityToolkit
DefaultGroupName={#MyAppName}
PrivilegesRequired=lowest
OutputDir=..\installer-output
OutputBaseFilename=PasswordSecurityToolkit-Setup-v2.0.0
Compression=lzma
SolidCompression=yes
WizardStyle=modern
UninstallDisplayIcon={app}\{#MyAppExeName}
ArchitecturesAllowed=x64compatible

[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"

[Tasks]
Name: "desktopicon"; Description: "Crear acceso directo en el escritorio"; GroupDescription: "Accesos directos:"; Flags: unchecked

[Files]
Source: "..\dist\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Abrir Password Security Toolkit"; Flags: nowait postinstall skipifsilent
