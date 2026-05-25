# PowerShell Script to Update and Push DSA Training Project to GitHub

Clear-Host
Write-Host "==================================================" -ForegroundColor Cyan
Write-Host "🚀 Git Push Automator for DSA Training Repository" -ForegroundColor Cyan
Write-Host "==================================================" -ForegroundColor Cyan
Write-Host

# 1. Check if Git is installed
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Error: Git is not installed or not in your system PATH." -ForegroundColor Red
    Write-Host "Please install Git and try again." -ForegroundColor Yellow
    Exit
}

# 2. Check if .git is initialized
if (-not (Test-Path .git)) {
    Write-Host "🔧 Git is not initialized in this folder. Initializing..." -ForegroundColor Yellow
    git init
    git branch -M main
}

# 3. Check for existing remote
$remoteUrl = git remote get-url origin 2>$null

if (-not $remoteUrl) {
    Write-Host "🌍 No GitHub remote URL configured for this repository." -ForegroundColor Yellow
    Write-Host "Please enter your GitHub Repository URL (e.g., https://github.com/kiranrewatkar/DSA-Training.git):" -NoNewline
    $inputUrl = Read-Host
    
    if (-not $inputUrl) {
        Write-Host "❌ Error: A repository URL is required." -ForegroundColor Red
        Exit
    }
    
    git remote add origin $inputUrl.Trim()
    Write-Host "✅ Remote 'origin' added: $inputUrl" -ForegroundColor Green
} else {
    Write-Host "🌍 Current remote URL: $remoteUrl" -ForegroundColor Green
    Write-Host "Do you want to use this remote? (y/n): " -NoNewline
    $choice = Read-Host
    if ($choice.ToLower() -eq 'n') {
        Write-Host "Please enter the new GitHub Repository URL:" -NoNewline
        $inputUrl = Read-Host
        if ($inputUrl) {
            git remote set-url origin $inputUrl.Trim()
            Write-Host "✅ Remote URL updated to: $inputUrl" -ForegroundColor Green
        }
    }
}

# 4. Check status and stage files
Write-Host "`n🔍 Checking repository status..." -ForegroundColor Cyan
git status

Write-Host "`n📦 Staging all files..." -ForegroundColor Cyan
git add .

# 5. Commit changes
Write-Host "`nEnter commit message (press Enter for: 'Update DSA training files'): " -NoNewline
$commitMsg = Read-Host
if (-not $commitMsg) {
    $commitMsg = "Update DSA training files"
}

git commit -m $commitMsg

# 6. Push to remote
$branchName = (git branch --show-current).Trim()
if (-not $branchName) {
    $branchName = "main"
}

Write-Host "`n🚀 Pushing to GitHub (branch: $branchName)..." -ForegroundColor Cyan
git push -u origin $branchName

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n🎉 Successfully pushed updates to GitHub!" -ForegroundColor Green
} else {
    Write-Host "`n❌ Push failed. If this is a new repository or has conflicting changes, you may need to force push or pull first." -ForegroundColor Red
}

Write-Host "`nPress any key to exit..."
[void][System.Console]::ReadKey($true)
