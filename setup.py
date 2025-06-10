import pymongo

klient = pymongo.MongoClient("mongodb://localhost:27017/")

db = klient["BazaNASA"]
astronauci = db["astronauci"]
misje = db["misje"]
rakiety = db["rakiety"]

astronauci.insert_many([
    {"Imie": "Jan", "Nazwisko": "Kowalski", "Wiek": 32, "Pochodzenie": "Polska", "Ranga": "Kapitan", "MisjaID": 1},
    {"Imie": "Carlos", "Nazwisko": "Ramírez", "Wiek": 36, "Pochodzenie": "Hiszpania", "Ranga": "Kapitan", "MisjaID": 2},
    {"Imie": "Aiko", "Nazwisko": "Tanaka", "Wiek": 28, "Pochodzenie": "Japonia", "Ranga": "Porucznik", "MisjaID": 3},
    {"Imie": "Liam", "Nazwisko": "O'Connor", "Wiek": 40, "Pochodzenie": "Irlandia", "Ranga": "Major", "MisjaID": 4},
    {"Imie": "Fatima", "Nazwisko": "Al-Fulan", "Wiek": 34, "Pochodzenie": "Egipt", "Ranga": "Kapitan", "MisjaID": 5},
    {"Imie": "Noah", "Nazwisko": "Miller", "Wiek": 37, "Pochodzenie": "USA", "Ranga": "Pułkownik", "MisjaID": 6},
    {"Imie": "Katarzyna", "Nazwisko": "Zielińska", "Wiek": 35, "Pochodzenie": "Polska", "Ranga": "Kapitan", "MisjaID": 7},
    {"Imie": "Tomasz", "Nazwisko": "Lewandowski", "Wiek": 38, "Pochodzenie": "Polska", "Ranga": "Pułkownik", "MisjaID": 8},
    {"Imie": "Ewa", "Nazwisko": "Dąbrowska", "Wiek": 30, "Pochodzenie": "Polska", "Ranga": "Porucznik", "MisjaID": 9},
    {"Imie": "Lebo", "Nazwisko": "Mokoena", "Wiek": 35, "Pochodzenie": "RPA", "Ranga": "Major", "MisjaID": 10}
])

misje.insert_many([
    {"Kryptonim": "APOLLO 21", "Opis": "Załogowy lot na powierzchnię Księżyca w celu zbierania próbek regolitu", "STATUS": "ZAKOŃCZONY", "rakietaID": 1},
    {"Kryptonim": "OPERACJA SOL", "Opis": "Bezzałogowa misja sondy do obserwacji aktywności słonecznej", "STATUS": "PLANOWANY", "rakietaID": 2},
    {"Kryptonim": "MISJA FUJI", "Opis": "Orbitalna misja klimatyczna nad Azją Wschodnią z naciskiem na Japonię", "STATUS": "TRWA", "rakietaID": 3},
    {"Kryptonim": "ZIELONA WYSPA", "Opis": "Satellitarna analiza zmian środowiskowych Irlandii z niskiej orbity", "STATUS": "ZAKOŃCZONY", "rakietaID": 7},
    {"Kryptonim": "STRAŻ NILU", "Opis": "Monitorowanie poziomu wody i zanieczyszczeń w dorzeczu Nilu", "STATUS": "PLANOWANY", "rakietaID": 5},
    {"Kryptonim": "CIEŃ GÓR", "Opis": "Orbitalna obserwacja przesunięć tektonicznych Gór Skalistych", "STATUS": "TRWA", "rakietaID": 6},
    {"Kryptonim": "PATROL PÓŁNOC", "Opis": "Misja polarna do monitorowania zlodowacenia i dryfu lodowców Arktyki", "STATUS": "ZAKOŃCZONY", "rakietaID": 9},
    {"Kryptonim": "TARCZA KARPAT", "Opis": "Czujnikowy zwiad Karpat w celu wczesnego wykrywania pożarów i osuwisk", "STATUS": "PLANOWANY", "rakietaID": 8},
    {"Kryptonim": "ECHO MAZURY", "Opis": "Misja hydrologiczna z orbity nad jeziorem Śniardwy i otaczającym regionem", "STATUS": "TRWA", "rakietaID": 10},
    {"Kryptonim": "DRAKENSBERG", "Opis": "Badania geologiczne i pogodowe w rejonie Gór Smoczych w Afryce", "STATUS": "ZAKOŃCZONY", "rakietaID": 4}

])

rakiety.insert_many([
    {"Nazwa": "Boeing-237", "Firma": "Boeing", "Numer": 3653},
    {"Nazwa": "Falcon-X", "Firma": "SpaceX", "Numer": 4821},
    {"Nazwa": "Soyuz-MS", "Firma": "Roscosmos", "Numer": 3290},
    {"Nazwa": "Ariane-6", "Firma": "Arianespace", "Numer": 7782},
    {"Nazwa": "H-IIA", "Firma": "Mitsubishi Heavy Industries", "Numer": 1904},
    {"Nazwa": "New Shepard", "Firma": "Blue Origin", "Numer": 5738},
    {"Nazwa": "GSLV Mk III", "Firma": "ISRO", "Numer": 2647},
    {"Nazwa": "Long March 5", "Firma": "CNSA", "Numer": 8329},
    {"Nazwa": "Electron", "Firma": "Rocket Lab", "Numer": 1955},
    {"Nazwa": "Terran R", "Firma": "Relativity Space", "Numer": 6091}
])

print("Dodano BazaNASA do MongoDB...")