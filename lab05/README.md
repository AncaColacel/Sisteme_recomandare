# Laboratorul 5 – Similaritatea cărților cu cosine similarity

## Dataset

Am folosit același dataset `books.csv` cu 6.810 de cărți, utilizat în laboratoarele 2 și 3. Pentru fiecare carte am comparat textul din coloana `description`, iar coloana `isbn13` identifică unic cartea. În calcul au intrat 6.548 de cărți cu descrieri ne-goale.

Descrierile sunt text simplu, fără tag-uri HTML. În prima etapă, scriptul uniformizează spațiile și transformă textul în litere mici.

## Metodă

În etapa următoare, `TfidfVectorizer` transformă descrierile în vectori TF-IDF și elimină stopwords-urile în limba engleză. Apoi scriptul calculează cosine similarity între vectorii tuturor perechilor de cărți.

## Rulare

Instalează dependențele dacă este nevoie:

```bash
pip install pandas numpy scikit-learn
```

Din folderul `lab05`, rulează:

```bash
python book_similarity.py
```

## Fișiere generate

- `cosine_similarity_matrix.npz` – matricea completă de similaritate, comprimată. Se încarcă în Python cu `numpy.load("cosine_similarity_matrix.npz")["similarities"]`.
- `book_index.csv` – asocierea dintre indicii rândurilor/coloanelor matricei și `isbn13`, titlu, autor și categorie.

## Exemplu de pereche asemănătoare

**Baby Einstein: Babies** (ISBN `9780786808380`) și **Baby Einstein: Dogs** (ISBN `9780786808397`) au scorul cosine similarity **0,936**. Sunt titluri diferite din aceeași serie pentru copii mici. Ambele descrieri vorbesc despre cărți care folosesc artă, ilustrații și fotografii pentru a-i familiariza pe bebeluși cu animale și alte imagini. Scorul se găsește la intersecția rândurilor și coloanelor celor două cărți în matrice, folosind indicii din `book_index.csv`.
