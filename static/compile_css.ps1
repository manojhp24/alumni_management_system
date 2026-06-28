# Tailwind CSS Compiler script for local development
Write-Host "Starting Tailwind CSS compilation..." -ForegroundColor Green
Write-Host "Source: ./static/src/input.css" -ForegroundColor Cyan
Write-Host "Target: ./static/css/output.css" -ForegroundColor Cyan

# Run compiler in watch mode
npx tailwindcss -i ./static/src/input.css -o ./static/css/output.css --watch
