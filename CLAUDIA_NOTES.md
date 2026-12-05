# **Dokumentation av mitt bidrag**

## **Ansvarsområde**

Datainläsning, datakontroll, datarensning, datumhantering, nyckeltal, beräkningsfunktioner och automatiska tester.

## **Utvecklingsmiljö**

- Python 3.14.7
- Visual Studio Code
- Jupyter Notebook
- Pandas
- NumPy
- Git och GitHub

## **Filer**

| Fil | Beskrivning |
|---|---|
| notebooks/claudia_analysis.ipynb | Databearbetning, beräkningar och metodförklaringar |
| src/metrics.py | Återanvändbara beräkningsfunktioner |
| tests/test_metrics.py | Automatiska tester |

## **Installation**

Kör följande kommandon från projektets huvudmapp i PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Öppna notebooken i VS Code och välj Python-miljön från .venv.

## **Tester**

```powershell
python -m unittest discover -s tests -p "test_metrics.py" -v
```

Testerna kontrollerar beräkningar, felhantering och att originaldatan inte ändras.

## **Samarbete**

Beräkningsfunktionerna kan importeras från src/metrics.py och användas av resten av gruppen i den gemensamma rapporten.