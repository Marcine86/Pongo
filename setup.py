import pymongo

klient = pymongo.MongoClient("mongodb://localhost:27017/")

db = klient["BazaNASA"]
astronauci = db["astronauci"]
misje = db["misje"]
rakiety = db["rakiety"]

astronauci.insert_many([
    {"_id": 1, "Imie": "Jan", "Nazwisko": "Kowalski", "Wiek": 32, "Pochodzenie": "Polska", "Ranga": "Kapitan", "MisjaID": 1},
    {"_id": 2, "Imie": "Carlos", "Nazwisko": "Ramírez", "Wiek": 36, "Pochodzenie": "Hiszpania", "Ranga": "Kapitan", "MisjaID": 2},
    {"_id": 3, "Imie": "Aiko", "Nazwisko": "Tanaka", "Wiek": 28, "Pochodzenie": "Japonia", "Ranga": "Porucznik", "MisjaID": 3},
    {"_id": 4, "Imie": "Liam", "Nazwisko": "O'Connor", "Wiek": 40, "Pochodzenie": "Irlandia", "Ranga": "Major", "MisjaID": 4},
    {"_id": 5, "Imie": "Fatima", "Nazwisko": "Al-Fulan", "Wiek": 34, "Pochodzenie": "Egipt", "Ranga": "Kapitan", "MisjaID": 5},
    {"_id": 6, "Imie": "Noah", "Nazwisko": "Miller", "Wiek": 37, "Pochodzenie": "USA", "Ranga": "Pułkownik", "MisjaID": 6},
    {"_id": 7, "Imie": "Katarzyna", "Nazwisko": "Zielińska", "Wiek": 35, "Pochodzenie": "Polska", "Ranga": "Kapitan", "MisjaID": 7},
    {"_id": 8, "Imie": "Tomasz", "Nazwisko": "Lewandowski", "Wiek": 38, "Pochodzenie": "Polska", "Ranga": "Pułkownik", "MisjaID": 8},
    {"_id": 9, "Imie": "Ewa", "Nazwisko": "Dąbrowska", "Wiek": 30, "Pochodzenie": "Polska", "Ranga": "Porucznik", "MisjaID": 9},
    {"_id": 10, "Imie": "Lebo", "Nazwisko": "Mokoena", "Wiek": 35, "Pochodzenie": "RPA", "Ranga": "Major", "MisjaID": 10}
])

misje.insert_many([
    {"_id": 1, "Kryptonim": "APOLLO 21", "Opis": "Załogowy lot na powierzchnię Księżyca w celu zbierania próbek regolitu", "STATUS": "ZAKOŃCZONY", "rakietaID": 1},
    {"_id": 2, "Kryptonim": "OPERACJA SOL", "Opis": "Bezzałogowa misja sondy do obserwacji aktywności słonecznej", "STATUS": "PLANOWANY", "rakietaID": 2},
    {"_id": 3, "Kryptonim": "MISJA FUJI", "Opis": "Orbitalna misja klimatyczna nad Azją Wschodnią z naciskiem na Japonię", "STATUS": "TRWA", "rakietaID": 3},
    {"_id": 4, "Kryptonim": "ZIELONA WYSPA", "Opis": "Satellitarna analiza zmian środowiskowych Irlandii z niskiej orbity", "STATUS": "ZAKOŃCZONY", "rakietaID": 7},
    {"_id": 5, "Kryptonim": "STRAŻ NILU", "Opis": "Monitorowanie poziomu wody i zanieczyszczeń w dorzeczu Nilu", "STATUS": "PLANOWANY", "rakietaID": 5},
    {"_id": 6, "Kryptonim": "CIEŃ GÓR", "Opis": "Orbitalna obserwacja przesunięć tektonicznych Gór Skalistych", "STATUS": "TRWA", "rakietaID": 6},
    {"_id": 7, "Kryptonim": "PATROL PÓŁNOC", "Opis": "Misja polarna do monitorowania zlodowacenia i dryfu lodowców Arktyki", "STATUS": "ZAKOŃCZONY", "rakietaID": 9},
    {"_id": 8, "Kryptonim": "TARCZA KARPAT", "Opis": "Czujnikowy zwiad Karpat w celu wczesnego wykrywania pożarów i osuwisk", "STATUS": "PLANOWANY", "rakietaID": 8},
    {"_id": 9, "Kryptonim": "ECHO MAZURY", "Opis": "Misja hydrologiczna z orbity nad jeziorem Śniardwy i otaczającym regionem", "STATUS": "TRWA", "rakietaID": 10},
    {"_id": 10, "Kryptonim": "DRAKENSBERG", "Opis": "Badania geologiczne i pogodowe w rejonie Gór Smoczych w Afryce", "STATUS": "ZAKOŃCZONY", "rakietaID": 4}

])

rakiety.insert_many([
    {"_id": 1, "Nazwa": "Boeing-237", "Firma": "Boeing", "Numer": 3653},
    {"_id": 2, "Nazwa": "Falcon-X", "Firma": "SpaceX", "Numer": 4821},
    {"_id": 3, "Nazwa": "Soyuz-MS", "Firma": "Roscosmos", "Numer": 3290},
    {"_id": 4, "Nazwa": "Ariane-6", "Firma": "Arianespace", "Numer": 7782},
    {"_id": 5, "Nazwa": "H-IIA", "Firma": "Mitsubishi Heavy Industries", "Numer": 1904},
    {"_id": 6, "Nazwa": "New Shepard", "Firma": "Blue Origin", "Numer": 5738},
    {"_id": 7, "Nazwa": "GSLV Mk III", "Firma": "ISRO", "Numer": 2647},
    {"_id": 8, "Nazwa": "Long March 5", "Firma": "CNSA", "Numer": 8329},
    {"_id": 9, "Nazwa": "Electron", "Firma": "Rocket Lab", "Numer": 1955},
    {"_id": 10, "Nazwa": "Terran R", "Firma": "Relativity Space", "Numer": 6091}
])

print("Dodano BazaNASA do MongoDB...")