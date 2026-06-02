# 🧺 VaskeApp – Flask Booking System

## 📌 Projektbeskrivelse

VaskeApp er en MVP (Minimum Viable Product) udviklet som et simpelt bookingsystem til et vaskeri. Applikationen gør det muligt for brugere at reservere tider til vaskemaskiner, mens en administrator kan administrere maskinerne.

Projektet er udviklet som en del af et Python/Flask kursus og demonstrerer grundlæggende webudvikling, backend-struktur og databasehåndtering.

---

## 🚀 Funktioner

### 👤 Bruger

* Opret/login system
* Se tilgængelige vaskemaskiner
* Book tider til vask
* Overblik over egne bookinger

### 🔧 Administrator

* Opret, rediger og slet vaskemaskiner
* Administrere systemets ressourcer

---

## 🛠️ Teknologier

* Python 🐍
* Flask 🌐
* SQLite 🗄️
* HTML / CSS 🎨
* MVC-inspireret struktur (models, routes, services)

---

## 📁 Projektstruktur (eksempel)

```
/app
  /models
  /routes
  /services
  /templates
  /static
/data
  create_db.py
  seed.py
instance/
run.py
```

---

## ⚙️ Installation og opsætning

### 1. Klon projektet

```bash
git clone <repo-url>
cd VaskeApp
```

### 2. Installer dependencies

```bash
pip install flask
```

### 3. Opret database (hvis nødvendigt)

```bash
python -m data.create_db
python -m data.seed
```

### 4. Kør applikationen

```bash
flask run
```

---

## 💡 Mulige forbedringer

* Forbedret UI/UX design
* Notifikationer ved booking
* Kalender-visning af ledige tider
* Mobilvenligt design
* Real-time opdateringer

---

## 🎯 Formål

Projektet blev udviklet for at demonstrere forståelse for:

* Flask web development
* Database design og håndtering
* MVC-arkitektur
* CRUD funktionalitet
* Login/auth systemer

---

## 👨‍💻 Udvikler

Lavede som del af et avanceret Python kursus (Itucation)
