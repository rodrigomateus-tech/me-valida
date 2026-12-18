# Abre o ME.Valida no modo de demonstração (dados fictícios, sem internet).
# Uso, na raiz do repositório: powershell -ExecutionPolicy Bypass -File scripts\demo.ps1
$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "..")

if (-not (Test-Path ".venv")) {
    Write-Host "Criando o ambiente virtual em .venv..."
    python -m venv .venv
}
& ".venv\Scripts\Activate.ps1"
Write-Host "Instalando as dependências..."
python -m pip install --quiet -r requirements.txt

Write-Host "Abra http://127.0.0.1:5000 no navegador. Para parar, use Ctrl+C."
$env:ME_VALIDA_DEMO = "1"
python -m flask --app validador.web run
