@echo off
echo ============================================
echo   Area Calculator - Windows Installer Build
echo   by SATJA v1.0
echo ============================================
echo.

:: Check Node.js
node -v > nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Node.js not found.
    echo Please install Node.js from https://nodejs.org
    pause
    exit /b 1
)
echo [OK] Node.js found:
node -v
echo.

:: Check npm
npm -v > nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] npm not found.
    pause
    exit /b 1
)
echo [OK] npm found:
npm -v
echo.

:: Install dependencies
echo [1/2] Installing dependencies...
call npm install
if %errorlevel% neq 0 (
    echo [ERROR] npm install failed.
    pause
    exit /b 1
)
echo [OK] Dependencies installed.
echo.

:: Build installer
echo [2/2] Building installer...
call npm run dist
if %errorlevel% neq 0 (
    echo [ERROR] Build failed.
    pause
    exit /b 1
)

echo.
echo ============================================
echo   Build complete! Check the dist/ folder.
echo ============================================
echo.
if exist dist (
    explorer dist
)
pause
