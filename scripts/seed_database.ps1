Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"
Push-Location "$PSScriptRoot\..\backend"
try {
  python .\seed\seed_database.py
}
finally {
  Pop-Location
}
