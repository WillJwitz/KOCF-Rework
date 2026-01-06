# Stop on errors
$ErrorActionPreference = "Stop"

# Run Flask app
Write-Host "Starting Flask server..."
python ./App/app.py
