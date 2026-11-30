@echo off
powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { $_.Name -like 'py*' -and $_.CommandLine -like '*watcher.pyw*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"
echo Watcher stopped.
pause