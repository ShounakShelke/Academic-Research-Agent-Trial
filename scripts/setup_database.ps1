Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"
Push-Location "$PSScriptRoot\..\backend"
try {
  python -m alembic upgrade head
  python .\seed\seed_database.py
}
finally {
  Pop-Location
}
