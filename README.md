# Esame 24/01/2024 - Turno Unico - Versione Python Base

Conversione in Python/Flet del progetto JavaFX caricato.

## Contenuto

- `main.py`: entry point Flet.
- `UI/view.py`: interfaccia gia pronta.
- `UI/controller.py`: controller con metodi TODO.
- `model/model.py`: model con grafo NetworkX e metodi TODO.
- `database/DAO.py`: DAO con query TODO.
- `database/DB_connect.py`: connessione MySQL al database `go_sales`.
- `model/`: classi dati convertite dal progetto Java.
- `database/GOsales.sql`: database originale.
- `2024-01-24.pdf`: testo originale del tema.

## Avvio

1. Importa `database/GOsales.sql` in MySQL/MariaDB.
2. Controlla username e password in `database/DB_connect.py`.
3. Installa le dipendenze:

```bash
pip install -r Requirements.txt
```

4. Avvia:

```bash
python main.py
```

Il programma parte subito. Controller, Model e DAO sono volutamente lasciati come base/TODO per permetterti di risolvere l'esame.
