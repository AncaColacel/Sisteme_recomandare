# Sisteme de Recomandare — Proiecte și Laboratoare

Acest repository conține rezolvările și temele practice realizate în cadrul cursului **Sisteme de Recomandare** (Master, Facultatea de Automatică și Calculatoare, Universitatea Națională de Știință și Tehnologie POLITEHNICA București).

---

## 📂 Cuprins Laboratoare

### 🔹 [Laboratorul 01: Colectarea Datelor Implicite](lab01/)
- **Descriere:** Colectarea evenimentelor și contextului utilizatorului (HTTP Headers, User-Agent, rezoluție ecran, geolocație/ip etc.) prin intermediul unei aplicații Flask.
- **Fișiere:** Script de tracking (`track.py`), pagină web de colectare (`index.html`) și log-ul de evenimente generat (`track_Colacel_Anca-Maria.json`).

### 🔹 [Laboratorul 02: Recombee — Definire Proprietăți Catalog](lab02/)
- **Descriere:** Integrarea platformei Recombee și crearea schemei de date pentru un catalog de cărți.
- **Dataset:** `books.csv` (6.810 cărți cu atribute precum autor, rating, descriere, categorii, pagini).
- **Fișiere:** Script API (`recombee_properties.py`), configurare variabile de mediu (`.env` / `.env.example`) și documentația aferentă (`README.md`).

### 🔹 [Laboratorul 03: Recombee — Trimitere Items](lab03/)
- **Descriere:** Popularea catalogului Recombee cu item-urile din dataset folosind cereri optimizate de tip Batch.
- **Dataset:** `books.csv` (6.810 cărți încărcate cu atribute complete).
- **Fișiere:** Script API (`recombee_items.py`), configurare variabile de mediu (`.env` / `.env.example`) și documentația aferentă (`README.md`).

### 🔹 [Laboratorul 04: Dezvoltarea unei ontologii în WebProtégé](lab04/)
- **Descriere:** Proiectarea și implementarea unei ontologii OWL/RDF pentru domeniul Pizza în Stanford WebProtégé.
- **Elemente:** Ierarhie completă de clase (`Pizza`, `Topping`, `Person`), 3 proprietăți de obiect, 3 proprietăți de date, 6 instanțe/indivizi și identificare securizată cu hash SHA-256.
- **Fișiere:** Documentație (`README.md`), fișier predare link Moodle (`ontologie.txt`), script hash (`my_hash.py`).

### 🔹 [Laboratorul 05: Similaritatea cărților cu cosine similarity](lab05/)
- **Descriere:** Calcularea similarității dintre descrierile cărților folosind TF-IDF și cosine similarity.
- **Dataset:** `books.csv` cu 6.810 de cărți; 6.548 descrieri ne-goale folosite în calcul.
- **Fișiere:** Script de calcul (`book_similarity.py`), matricea de similaritate (`cosine_similarity_matrix.npz`), indexul cărților (`book_index.csv`) și documentația (`README.md`).

### 🔹 [Laboratorul 06: Recombee — Interacțiuni și recomandări](lab06/)
- **Descriere:** Generarea utilizatorilor și a interacțiunilor `AddDetailView`, trimiterea lor în loturi (`Batch`) și solicitarea recomandărilor pentru `demo_user` prin API-ul Recombee.
- **Dataset:** Același `books.csv` de la laboratorul 3; `isbn13` este folosit ca ID al item-ului.
- **Fișiere:** Script de interacțiuni și recomandări (`recombee_interactions.py`), documentație și rezultate (`ro/README.md`), fișier cu linkul repository-ului pentru predare (`LINK_REPO.txt`).

---

## 🛠️ Instalare și Rulare

1. **Creare mediu virtual Python:**
   ```bash
   python -m venv .venv
   ```

2. **Activare mediu virtual:**
   - **Windows (PowerShell):**
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS:**
     ```bash
     source .venv/bin/activate
     ```

3. **Instalarea pachetelor necesare:**
   ```bash
   pip install -r requirements.txt
   ```

---

**Autor:** Anca-Maria Colăcel
