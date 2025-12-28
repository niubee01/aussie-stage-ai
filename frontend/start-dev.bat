@echo off
echo Starting frontend dev server...

:: Set the PATH to include Node.js directory
set PATH=C:\Program Files\nodejs;%PATH%

:: Navigate to the frontend directory
cd /d "d:\trae project\test 1\aussie-stage-ai\frontend"

:: Run npm run dev
npm run dev

:: Pause to see any errors
pause