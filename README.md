# Simple Python Calculator

This project contains a small Python calculator package with:

- a CLI version for the terminal
- a GUI version that opens in a separate Windows window using `tkinter`
- a mobile-friendly web version for desktop and iPhone browsers
- VS Code launch profiles for running or debugging either version
- symbolic math powered by `sympy`
- scientific numerical tools powered by `scipy`

## Requirements

- Python 3
- `sympy` for symbolic expressions such as `sqrt(2)`, `ln(e)`, and `sin(pi/2)`
- `scipy` for numerical scientific tasks such as integration and root finding

## Project structure

```text
calculator/
    __init__.py
    cli.py
    gui.py
    input_utils.py
    main.py
    operations.py
    scientific.py
    symbolic.py
    webapp.py
README.md
scripts/
    build-gui.ps1
tests/
    ...
web/
    index.html
    styles.css
    app.js
```

## Run the CLI version

Open a terminal in this project folder and run:

```bash
python -m pip install sympy
python -m pip install scipy
python -m calculator.main
```

You can also run the file directly in VS Code:

```bash
python calculator/main.py
```

## Run the GUI version

To open the calculator in a separate window:

```bash
python -m pip install sympy
python -m pip install scipy
python -m calculator.gui
```

In VS Code, you can also open [gui.py](c:/Users/Hilay/Projects/codex-first-project/calculator/gui.py) and click the Run button.

For one-click debugging in VS Code:

1. Open the Run and Debug panel
2. Select `Calculator GUI`
3. Press `F5`

If `python` is not available in your PowerShell session, you can run Python by full path:

```powershell
C:\Users\Hilay\AppData\Local\Programs\Python\Python312\python.exe -m calculator.main
```

For the GUI version by full path:

```powershell
C:\Users\Hilay\AppData\Local\Programs\Python\Python312\python.exe -m calculator.gui
```

## Run the web version

Start the local web server:

```bash
python -m calculator.webapp
```

Then open this in your browser on the same computer:

```text
http://127.0.0.1:8000
```

To open it on your iPhone:

1. Make sure the computer and iPhone are on the same Wi-Fi network
2. Find your computer's local IP address
3. Open `http://YOUR-IP:8000` in Safari on the iPhone

Example:

```text
http://192.168.1.25:8000
```

Then in Safari you can use Share -> `Add to Home Screen` for a fast app-like shortcut.

## Deploy To GitHub Pages

This project now includes a GitHub Pages workflow at [.github/workflows/deploy-pages.yml](c:/Users/Hilay/Projects/codex-first-project/.github/workflows/deploy-pages.yml).

To publish:

1. Push the repository to GitHub
2. Make sure the default branch is `main`
3. In GitHub, open `Settings -> Pages`
4. Set the source to `GitHub Actions`
5. Push to `main` or run the workflow manually from the `Actions` tab

Notes:

- The workflow publishes the contents of the [web](c:/Users/Hilay/Projects/codex-first-project/web) folder
- The PWA paths were updated to work under a GitHub Pages repository path
- The `.nojekyll` file prevents GitHub Pages from trying to process the site with Jekyll

## Install As PWA

The web version now includes:

- a web app manifest
- a service worker for static asset caching
- a standalone app mode when launched from the home screen
- a persistent browser-side history list
- client-side calculation logic for offline use after the first load

### On iPhone

1. Start the server with `python -m calculator.webapp`
2. Open the site in Safari
3. Tap `Share`
4. Tap `Add to Home Screen`
5. Launch it from the home screen like an app

After the first successful load, the PWA can keep working offline for the browser-based calculator modes.

### On desktop browsers

In browsers that support install prompts, open the web app and use the install action from the address bar or browser menu.

## Build a Windows app

If you want a standalone Windows `.exe`, install `pyinstaller`:

```bash
python -m pip install pyinstaller
```

Then build the GUI app:

```bash
pwsh -File scripts/build-gui.ps1
```

The built executable will be created in the `dist` folder.

If you want to clean old build output first:

```bash
pwsh -File scripts/build-gui.ps1 -Clean
```

## Run the tests

This project uses `pytest` for automated tests.

Install the dependencies if needed:

```bash
python -m pip install pytest
python -m pip install sympy
python -m pip install scipy
```

Then run:

```bash
python -m pytest
```

## How to test the GUI

There are two kinds of GUI testing in this project.

### 1. Automated checks

Run:

```bash
python -m pytest
```

This now tests:

- number parsing
- calculation logic
- GUI helper functions such as token insertion and expression evaluation
- symbolic expressions such as `sqrt`, `ln`, `log`, and trigonometric functions
- scientific numerical tools such as integration and root finding
- web API helper functions used by the mobile web app

### 2. Manual GUI testing

Run the desktop app:

```bash
python -m calculator.gui
```

Then verify these flows manually:

1. Enter `12`, `3`, select `/`, click `Calculate`, and confirm the result is `12 / 3 = 4`.
2. Enter `1e1000` and `2`, select `+`, and confirm the result displays scientific notation.
3. Enter `3+4j` and `2`, select `+`, and confirm the result is `5+4j`.
4. Enter `8` and `0`, select `/`, and confirm a friendly error appears instead of a crash.
5. Use the keypad buttons to type numbers and confirm they are inserted into the active input field.
6. Click `Swap` and confirm the first and second values trade places.
7. Calculate several results and confirm they appear in the history panel.
8. Double-click a history item and confirm its result is copied into the active input field.
9. Click `Use Result` and confirm the latest result is copied into the selected input field.
10. Click `Clear All` and confirm both inputs, result text, and error text reset.
11. Switch to `Expression` mode, enter `sqrt(2)`, and confirm you get both an exact result and a decimal approximation.
12. Enter `ln(e)` and confirm the exact result is `1`.
13. Enter `sin(pi/2)` and confirm the exact result is `1`.
14. Switch to `Scientific` mode, choose `Integrate`, enter `x**2`, `0`, `1`, and confirm the result is close to `0.333333333333333`.
15. Choose `Root`, enter `x**2 - 2`, `1`, `2`, and confirm the result is close to `1.414213562...`.

## What the program does

The calculator will:

- Support a `Basic` mode with two numbers and an operation
- Support an `Expression` mode with functions such as `sqrt`, `ln`, `log`, `sin`, `cos`, `tan`, `exp`, `pi`, and `e`
- Support a `Scientific` mode for numerical tasks such as integration and root finding over an interval
- Support a browser-based mobile web interface
- Accept regular numbers, scientific notation, and complex numbers
- Validate number input
- Prevent division by zero
- Handle very large real-number results with scientific notation when needed
- Show exact symbolic results when possible
- Show a decimal approximation for symbolic expressions
- Let you perform another calculation until you choose to exit

## Code layout

- `calculator/operations.py` contains the calculation and number formatting logic
- `calculator/input_utils.py` contains parsing and input validation helpers
- `calculator/symbolic.py` contains symbolic expression parsing and evaluation with `sympy`
- `calculator/scientific.py` contains numerical scientific tools with `scipy`
- `calculator/webapp.py` contains the small HTTP server for the web version
- `calculator/cli.py` contains the terminal application
- `calculator/gui.py` contains the `tkinter` desktop window
- `calculator/main.py` keeps the old CLI entry point working
- `web/` contains the static frontend for the browser version

## Example usage

### CLI Example: Normal calculation

```text
Simple CLI Calculator
Enter the first number: 12
Enter the second number: 3
Enter an operation (+, -, *, /, ^): /
Result: 12 / 3 = 4
Do you want to perform another calculation? (y/n): n
Goodbye!
```

### CLI Example: Power calculation

```text
Simple CLI Calculator
Enter the first number: 2
Enter the second number: 4
Enter an operation (+, -, *, /, ^): ^
Result: 2 ^ 4 = 16
Do you want to perform another calculation? (y/n): n
Goodbye!
```

### CLI Example: Scientific notation

```text
Simple CLI Calculator
Enter the first number: 1e1000
Enter the second number: 2
Enter an operation (+, -, *, /, ^): +
Result: 1E+1000 + 2 = 1E+1000
Do you want to perform another calculation? (y/n): n
Goodbye!
```

### CLI Example: Complex numbers

```text
Simple CLI Calculator
Enter the first number: 3+4j
Enter the second number: 2
Enter an operation (+, -, *, /, ^): +
Result: 3+4j + 2 = 5+4j
Do you want to perform another calculation? (y/n): n
Goodbye!
```

### CLI Example: Invalid number input

```text
Simple CLI Calculator
Enter the first number: hello
Invalid number. Enter a real number, scientific notation, or complex value.
Enter the first number: 10
Enter the second number: 2
Enter an operation (+, -, *, /, ^): *
Result: 10 * 2 = 20
Do you want to perform another calculation? (y/n): n
Goodbye!
```

### CLI Example: Division by zero

```text
Simple CLI Calculator
Enter the first number: 8
Enter the second number: 0
Enter an operation (+, -, *, /, ^): /
Error: Division by zero is not allowed.
Do you want to perform another calculation? (y/n): n
Goodbye!
```

## GUI Usage

The GUI window includes:

- two input fields for numbers
- an operation dropdown
- a mode switch between `Basic` and `Expression`
- a `Scientific` mode for interval-based numerical tasks
- an expression field for symbolic math
- a scientific task selector
- a keypad for common calculator input
- a `Calculate` button
- a `Swap` button
- a `Clear All` button
- a result reuse button
- a history panel
- a result area
- an approximation area for symbolic expressions
- an info area for scientific tasks such as estimated integration error or root iterations
- an error message area

Press `Enter` in the window to calculate quickly.

## Web Usage

The web version includes:

- the same `Basic`, `Expression`, and `Scientific` modes
- a mobile-friendly layout for narrow screens
- a browser history panel
- fast access from Safari on iPhone
- installability as a PWA
- offline-capable browser-side calculations after initial caching
