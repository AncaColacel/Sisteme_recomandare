# Laborator 4: Dezvoltarea unei ontologii în WebProtégé

Acest modul conține specificația și configurarea ontologiei dezvoltate în cadrul laboratorului de **Sisteme de Recomandare**, folosind platforma **[WebProtégé Stanford](https://webprotege.stanford.edu/)**.

---

## 🔗 Acces Proiect WebProtégé

- **Link proiect WebProtégé:** [Pizza-Ontology-Laborator4](https://webprotege.stanford.edu/#projects/b19d426c-108e-4dfb-aeb2-db2694a29fa1)
- **Fișier predare Moodle:** [`ontologie.txt`](ontologie.txt)

---

## 🍕 Structura Ontologiei

### 1. Ierarhia Claselor (Classes)
- **`Pizza`**
  - `MargheritaPizza`
  - `MeatPizza`
  - `VegetarianPizza`
- **`Topping`**
  - `CheeseTopping`
  - `MeatTopping`
  - `VegetableTopping`
- **`Person`**
  - `Student`

---

### 2. Proprietăți (Properties)

#### A. Object Properties
- **`hasTopping`** (`Domain: Pizza`, `Range: Topping`) — leagă o pizza de ingredientele sale.
- **`likesPizza`** (`Domain: Person/Student`, `Range: Pizza`) — exprimă preferința unui utilizator/student pentru un sortiment de pizza.
- **`isToppingOf`** (`Domain: Topping`, `Range: Pizza`) — proprietate inversă pentru trasabilitatea topping-urilor.

#### B. Datatype Properties
- **`hasUserHash`** (`Range: xsd:string`) — stochează identificatorul securizat SHA-256 al studentului.
- **`hasPrice`** (`Range: xsd:decimal` / `xsd:double`) — prețul produsului.
- **`hasCalories`** (`Range: xsd:integer`) — valoarea calorică a produsului.

---

### 3. Indivizi (Instanțe) și Asignări de Valori

| Individ | Tip (Clasă) | Relații & Valori Asignate |
| :--- | :--- | :--- |
| **`euStudent`** | `Student` | • `hasUserHash`: `"c875fd0959edbd0decb550b9ed6b66ba0438f9e95f1e467050809755cd16f8f8"`<br>• `likesPizza`: `margheritaClasica` |
| **`margheritaClasica`** | `MargheritaPizza` | • `hasTopping`: `mozzarellaFresca`, `busuiocVerde`<br>• `hasPrice`: `32.5`<br>• `hasCalories`: `750` |
| **`diavolaSpeciala`** | `MeatPizza` | • `hasTopping`: `mozzarellaFresca`, `salamPicant`<br>• `hasPrice`: `39.0`<br>• `hasCalories`: `920` |
| **`mozzarellaFresca`** | `CheeseTopping` | Instanță de topping de brânză |
| **`salamPicant`** | `MeatTopping` | Instanță de topping de carne |
| **`busuiocVerde`** | `VegetableTopping` | Instanță de topping vegetal |

---

## 🔒 Securitate & Identificare Autor
Studentul autor este identificat în mod unic prin rularea scriptului [`my_hash.py`](my_hash.py) aplicat pe adresa instituțională, rezultând hash-ul SHA-256 salvat pe instanța `euStudent`:
```
c875fd0959edbd0decb550b9ed6b66ba0438f9e95f1e467050809755cd16f8f8
```
