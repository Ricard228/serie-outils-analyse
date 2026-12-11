# Génère le .docx, retire les entrées de dossiers du ZIP, valide, exporte en PDF via Word.
$ErrorActionPreference = "Stop"
$ici = $PSScriptRoot
$docx = Join-Path $ici "Article_Pauvrete_Ciblage_Togo_EHCVM2021-2022_v3.docx"
$pdf = [IO.Path]::ChangeExtension($docx, ".pdf")
$env:NODE_PATH = (npm root -g)
Push-Location $ici; node construire_article_v3.js; Pop-Location

# Supprime les entrées de dossiers (Word en ligne refuse parfois les ZIP qui en contiennent)
$code = @'
import sys, zipfile, shutil
src = sys.argv[1]; tmp = src + ".tmp"
with zipfile.ZipFile(src) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for it in zin.infolist():
        if not it.filename.endswith("/"):
            zout.writestr(it, zin.read(it.filename))
shutil.move(tmp, src)
'@
$f = Join-Path $env:TEMP "nettoie_zip.py"; Set-Content $f $code -Encoding utf8
& "C:\Users\RICHARD\anaconda3\python.exe" -I $f $docx

$w = New-Object -ComObject Word.Application; $w.Visible = $false; $w.DisplayAlerts = 0
try {
  $d = $w.Documents.Open($docx, $false, $true)
  "Pages : " + $d.ComputeStatistics(2)
  $d.ExportAsFixedFormat($pdf, 17)
  $d.Close(0)
} finally { $w.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($w) }
Get-Item $docx, $pdf | Select-Object Name, @{n = 'Ko'; e = { [int]($_.Length / 1KB) } }


