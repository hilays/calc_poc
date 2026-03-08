param(
    [switch]$Clean
)

if ($Clean) {
    Remove-Item -Recurse -Force build, dist -ErrorAction SilentlyContinue
    Remove-Item -Force calculator-gui.spec -ErrorAction SilentlyContinue
}

python -m PyInstaller `
    --name calculator-gui `
    --onefile `
    --windowed `
    --collect-submodules tkinter `
    calculator/gui.py
