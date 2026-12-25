Przewodnik po interfejsie webowym OSPy w jezyku polskim
====

## Natywne API mobilne

Zobacz pełną
[dokumentację Mobile API v1](../../api/docs/Mobile_API_v1.md), dostępną także
w Pomocy OSPy w sekcji **API**.

## Aplikacje mobilne i natychmiastowe powiadomienia

Zwykła komunikacja aplikacji i dostarczanie push to oddzielne ścieżki. Podczas normalnej pracy aplikacja Android łączy się z lokalnym lub zdalnym adresem zapisanym dla instalacji, sprawdza HTTPS, uwierzytelnia się tokenami Mobile API v1 przypisanymi do instalacji, odczytuje stan i wysyła do OSPy dozwolone polecenia.

Dla push OSPy nie czeka na połączenie aplikacji. Pasujące zdarzenie trafia do ograniczonej kolejki w tle; OSPy podpisuje żądanie HTTPS do relay, relay je sprawdza i zleca Firebase Cloud Messaging obudzenie Androida oraz pokazanie powiadomienia systemowego. Błąd relay lub FCM nie blokuje nawadniania.

W **Opcje → Aplikacje mobilne**, pomiędzy kartami **Użytkownicy** i **Bezpieczeństwo**, administrator konfiguruje adres HTTPS przekaźnika push i włącza natychmiastowe powiadomienia. Strona korzysta z tej samej listy sparowanych urządzeń co mobilne API i pokazuje użytkownika, rolę, wersję aplikacji, czas sparowania i ostatniej aktywności, stan push oraz ostatnie udane lub nieudane doręczenie. Dla każdego telefonu można wybrać kategorie: uruchomienie stacji, zatrzymanie stacji, deszcz, diagnostyka, aktualizacje i inne zdarzenia. Można wysłać test, wyrejestrować push albo unieważnić całe urządzenie wraz z tokenami logowania.

Przycisk **Dziennik komunikacji** otwiera trwałą, pozbawioną tajnych danych diagnostykę parowania, ponownego logowania, odnowienia lub odrzucenia tokenu odświeżania, wylogowania, unieważnienia urządzenia oraz dostarczania push. Administrator może filtrować według urządzenia i użytkownika, wyszukiwać, kopiować widoczne wyniki, wyczyścić historię i ustawić jej kołowy rozmiar. Domyślnie jest to 1000 wpisów; hasła, tokeny, kody drugiego składnika, tokeny FCM i sekrety podpisu nie są zapisywane.

OSPy nie przechowuje kluczy Firebase ani tokenu FCM telefonu. Aplikacja mobilna rejestruje token FCM bezpośrednio w przekaźniku; OSPy otrzymuje tylko niejawny identyfikator subskrypcji i sekret podpisu ograniczony do instalacji. Podpisane zdarzenia wysyła oddzielny ograniczony proces roboczy, dlatego brak Internetu lub przekaźnika nie opóźnia harmonogramu ani zaworów. Push jest domyślnie wyłączony, ale edytowalne pole przekaźnika jest wstępnie wypełnione oficjalnym adresem OSPy i wymaga HTTPS. Aktywne urządzenie trzeba najpierw odwołać, zanim jego rekord będzie można trwale usunąć; odwołane rekordy można usuwać pojedynczo lub wszystkie naraz. Ponowne logowanie z tej samej zapisanej instalacji Androida zachowuje jej tożsamość i zastępuje tokeny bez tworzenia kolejnego wiersza. Okresowa synchronizacja przy otwartej aplikacji pozostaje mechanizmem zapasowym. Dokładny kontrakt opisuje [Mobile API v1](../../api/docs/Mobile_API_v1.md#immediate-push-notifications).

Wspólna stopka OSPy zawiera bezpośredni odnośnik do oficjalnej aplikacji dla systemu Android w Google Play.

## SQLite jako magazyn główny (beta)

Gdy Diagnostyka zgłosi **Gotowość SQLite primary beta: Gotowe**, Opcje udostępnią pozycję **SQLite jako główny (beta)** w polu **Tryb magazynu ustawień**. Przed wejściem do tego trybu i wyjściem z niego OSPy tworzy pełną kopię zapasową systemu, zatwierdza razem zweryfikowane kopie SQLite i shelve/DBM, a następnie uruchamia się ponownie. Przy kolejnym starcie SQLite jest niezależnie weryfikowane przed użyciem jako źródło ustawień; zsynchronizowana kopia shelve/DBM pozostaje natychmiastowym zabezpieczeniem. Brak znacznika aktywacji, uszkodzona baza, niezgodna suma kontrolna lub schemat albo nieprawidłowe ustawienie bezpiecznie pozostawia OSPy na shelve/DBM i jest zgłaszane w Diagnostyce. Przełączenie nigdy nie następuje automatycznie, a powrót do trybu **Weryfikacja** jest zawsze dostępny przez tę samą procedurę kopii zapasowej i restartu.

    Instalacja OSPy
    Zaloguj się
    Strona główna
        Normalny - % czasu programu
        Aktywne – Opóźnienie spowodowane deszczem
        Harmonogram — ręczny
        Włączone - wyłączone
        Zatrzymaj wszystkie stacje
        Wykres bilansu wodnego
        Pomijane przez opóźnienie spowodowane deszczem
        Wykryty deszcz
        CPU temp
        CPU użycia
        Wersja oprogramowania
        Zewnętrzny adres IP
        Czas pracy
        Diagnostyka
    Opinie i zgłoszenia (Feedback)
    Programy
        Dodaj nowy program
        Grupy programów
        Dodaj grupę
        Zmień nazwę grupy
        Włącz lub wyłącz grupę
        Kopiuj grupę
        Usuń grupę
        Uruchom teraz
        Edytuj
        Kopiuj
        Przejdź do grupy
        Usuń wszystko
        Włącz lub wyłącz program
        Ostrzeżenie o kolizji
        Typ harmonogramu
            Wybrane dni (proste)
                Czas rozpoczęcia
                Czas trwania
                Powtórz
                Powtórzenia
                Pauza
            Wybrane dni (przedłużone)
                Harmonogram
            Powtórzenie (proste)
                Przerwa wodna
                Rozpoczęcie w
                Czas rozpoczęcia
                Czas trwania
                Powtórz
                Powtórzenia
                Pauza
            Powtórzenie (rozszerzone)
                Przerwa wodna
                Rozpoczęcie w
                Harmonogram
            Co tydzień (rozszerzony)
                poniedziałek-niedziela
            Niestandardowe
                Przerwa wodna
                Rozpoczęcie w
                Dzień 1 - Dzień 7
            Co tydzień (prognoza pogody)
                Nawadnianie min
                Nawadnianie maks
                Uruchom maks
                Stosunek pauzy
                Preferowane momenty wykonania
                    Dzień
                    Czas rozpoczęcia
                    Priorytet
                    Dodaj - Usuń
        Żadnych dostosowań
        Odcięcie
        Aktywuj Mistrza
    Uruchom raz
        Uruchom teraz
        Resetuj czas
    Wtyczki
        Zarządzaj
        Zainstaluj nową wtyczkę
            Wtyczka niestandardowa (ZIP)
            Github (https://github.com/martinpihrt/OSPy-plugins/archive/master.zip)
        Wyłącz wszystko
        Włącz wszystko
        Włącz sprawdzanie aktualizacji
        Załaduj zmiany
        Zmiany
        Automatyczne aktualizacje
    Zaloguj
        Dziennik zdarzeń
        Pobierz dziennik jako
        Wyczyść dziennik
        Usuń rekord E-mail
    Ustawienia
        Systemu
            Pokaż podpowiedzi
            Nazwa systemu
            Motyw systemowy
            Zegar 24-godzinny
            HTTP Adres IP
                Informacje o numerze portu
            HTTP/S port
            Pokaż wtyczki na stronie głównej
            Pokaż czujniki w domu
            Język systemu
            Pokaż zdjęcia na stacjach
        Pogoda
            Użyj Pogody
            Dostawca pogody
            Klucz API Stormglass
            Lokalizacja
        Użytkownicy
            Wyłącz zabezpieczenia
            Nazwa administratora
            Aktualne hasło
            Nowe hasło
            Potwierdź hasło
            Dodatkowi użytkownicy
        Bezpieczeństwo
            Ochrona formularzy
            Użyj dostępu HTTPS
            Nazwa domeny
            Użyj własnego dostępu HTTPS
            Źródło API obsługujące CORS
            Włącz API JSONP
            Zapamiętane loginy do przeglądarki
        Czujniki
            Hasło przesyłania oprogramowania sprzętowego
        Skonfiguruj stacje
            Użycie
                Informacje o trybach sekwencyjnych i współbieżnych
            Liczba wyjść
            Przerwa między sekcjami
            Minimalny czas działania
        Skonfiguruj Mistrza
            Stacja główna
            Opanuj dwie stacje
            Aktywuj przekaźnik
            Przesunięcie startu sekcji głównej
            Przesunięcie wyłączenia sekcji głównej
            Przesunięcie startu sekcji głównej 2
            Przesunięcie wyłączenia sekcji głównej 2
        Czujnik deszczu
            Użyj czujnika
            Normalnie otwarte
            Ustaw opóźnienie deszczu
            Czas opóźnienia w przypadku deszczu
        Rejestrowanie
            Włącz dziennik uruchomień
            Maksymalna liczba wpisów biegu
            Aktywuj nagrywanie e-maili
            Maksymalna liczba wpisów biegu
            Włącz dziennik zdarzeń
            Maksymalna liczba wpisów biegu
            Włącz dziennik debugowania
        Uruchom ponownie system
            Uruchom ponownie
            Uruchom ponownie
            Wyłączenie
            Domyślne
        Kopia zapasowa systemu
            Pobierz
            Prześlij
        Certyfikat SSL
            Prześlij
            Wygeneruj
    Stacja
        Stacja
        Imię
        Użycie
        Nawadnianie
        Magazyn
        Współczynnik ETo
        Regulacja balansu
        Połączono
        Ignoruj ​​deszcz
        NA głównym?
            Nieużywany
            WŁ. Główne
            WŁ. Główne 2
            WŁ. Główny program 1/2
        Notatki
        Obraz
    Czujniki
        Dodaj nowy czujnik
            Właściwości czujników
        Usuń wszystkie czujniki
    Pomoc
        OSPy
            Readme
            Changelog
            Programs
            Web Interface Guide - Czech
            Web Interface Guide - English
            Web Interface Guide - German
            Web Interface Guide - Polish
            Web Interface Guide - Russian
            Web Interface Guide - Serbian
            Web Interface Guide - Slovak
        API
            Readme
            Szczegóły
        Plug-ins
            Readme
            Usage Statistics
            LCD Display
            Pressure Monitor
            Voice Notification
            Pulse Output Test
            Button Control
            CLI Control
            System Watchdog
            Voltage and Temperature Monitor
            Remote Notifications
            System Information
            MQTT
            Air Temperature and Humidity Monitor
            Wind Speed Monitor
            Weather-based Rain Delay
            Relay Test
            UPS Monitor
            Water Consumption Counter
            SMS Modem
            Signaling Examples
            Email Notifications
            Remote FTP Control
            System Update
            Water Meter
            Energy Meter
            Webcam Monitor
            Weather-based Water Level Netatmo
            Direct 16 Relay Outputs
            MQTT Zone Broadcaster
            System Debug Information
            Weather-based Water Level
            Real Time and NTP time
            Water Tank
            Humidity Monitor
            Monthly Water Level
            Pressurizer
            Ping monitor
            Temperature Switch
            Pool Heating
            E-mail Notifications SSL
            Sunrise and Sunset
            Photovoltaic Boiler
            IP CAM
            Modbus stations
            CHMI
            Proto
            Label Maker
            IP Scanner
            Database Connector
            OSPy Backup
            MQTT Home Assistant
            Shelly Cloud Integration
            Current loop tanks monitor

----

# Instalacja OSPy
Zalecana czysta instalacja korzysta z Raspberry Pi OS lub Debiana 12 oraz Pythona 3.11 lub nowszego. Instalator zawsze pobiera stabilną gałąź OSPy `master`. Przy pierwszym uruchomieniu strona logowania wyświetla wygenerowane hasło administratora; po zalogowaniu należy je natychmiast zmienić w Opcjach.

## KORZYSTANIE Z SKRYPTU INSTALACYJNEGO
Zaloguj się do Pi za pomocą SSH. Wpisz lub skopiuj i wklej następujące polecenie:
Pamiętaj: w poleceniach Raspberry Pi rozróżniana jest wielkość liter.

```bash
wget https://raw.githubusercontent.com/martinpihrt/OSPy/master/ospy_setup.sh
sudo bash ospy_setup.sh
```

Instalator tworzy lub ponownie wykorzystuje `.venv` i uruchamia OSPy za pomocą jego Pythona. Dla istniejącej usługi natywnej wybierz **Prepare or repair the existing OSPy virtual environment**. Ustawienia, wtyczki, gałąź Git, logowanie i tunele zostają zachowane; po nieudanym uruchomieniu przywracana jest poprzednia konfiguracja usługi. Wymagany jest Python 3.11.2 lub nowszy. Zobacz [migrację środowiska](Clean_installation.md#python-virtual-environment-and-existing-installations).

Menu oddziela wymagania podstawowe od opcjonalnych pakietów MQTT i multimedialnych. Wybierz `/opt` albo katalog domowy użytkownika uruchamiającego skrypt. Instalator nigdy nie usuwa, nie resetuje ani automatycznie nie aktualizuje istniejącego repozytorium Git. Tworzy usługę z wersjonowanego szablonu systemd, uruchamia ją i sprawdza jej stan; w razie błędu pokazuje ostatnie komunikaty usługi. Ponowne uruchomienie jest zalecane tylko po zmianie I²C lub grup. Poprawna instalacja jest dostępna na porcie 8080. Szczegółowa bezpieczna procedura, ręczna aktualizacja i lokalne odzyskiwanie konta znajdują się w dokumencie Pomocy **Clean installation**.

----

# Wyloguj się
Po kliknięciu przycisku „Wyloguj się” użytkownik wylogowuje się z systemu.
    Wyloguj się

----

# Zaloguj się
Strona logowania zawiera pole tekstowe umożliwiające wprowadzenie nazwy i hasła. Domyślna nazwa to **admin**. Podczas pierwszej instalacji zostanie wygenerowane losowe hasło (hasło to należy następnie w ustawieniach zmienić na inne! Na stronie - zakładka „Ustawienia” zaleca się zmianę hasła (lub nawet nazwy) na własne, nowe hasło.
Wpisz nazwę, hasło i kliknij przycisk **ZALOGUJ SIĘ**.


----

# Strona główna
Strona główna jest głównym centrum sterowania interfejsem internetowym. Obejmuje to:

* Zegar pokazujący aktualny czas Na wszystkich stronach.
* Pasek nawigacyjny u góry umożliwiający poruszanie się pomiędzy stronami. Interfejs znajduje się także na innych stronach oprócz strony logowania.
* Zestaw przycisków do wprowadzania globalnych zmian w zachowaniu systemu.
* Oś czasu zawierająca informacje o zakończonych i zaplanowanych zdarzeniach związanych z nawadnianiem.
* Wykres przedstawiający informacje o zdarzeniach związanych z nawadnianiem.
* Stopka znajdująca się na wszystkich stronach (jeśli użytkownik jest zalogowany). Stopka zawiera: temperaturę procesora, wykorzystanie procesora, wersję oprogramowania, zewnętrzny adres IP, czas działania systemu operacyjnego.
* Niektóre rozszerzenia mogą dodawać stronę główną i inne elementy. Na przykład rozszerzenie astralne dodaje do osi czasu graficzne reprezentacje wschodu i zachodu słońca. Kolumna graficzna monitorująca zbiornik wyrównawczy z objętością i ilością wody.


## Normalny - % czasu programu
Przycisk umożliwiający ustawienie „poziomu wody” jako procentu całkowitego czasu działania wszystkich programów nawadniających (w przypadku programów można zwiększyć lub zmniejszyć ustawiony czas).

## Aktywne — opóźnienie spowodowane deszczem
Opóźnienie spowodowane deszczem. Przycisk umożliwiający wstrzymanie nawadniania na określony czas dla wszystkich stacji z wyjątkiem tych, które na stronie Stacje zostały ustawione tak, aby ignorowały deszcz.

## Harmonogram — ręczny
Harmonogram — ręczny. Przycisk przełączający system pomiędzy trybem harmonogramu (tryb automatyczny) a trybem ręcznym, który umożliwia bezpośrednie sterowanie stacjami.

## Włączone - wyłączone
Przycisk umożliwiający włączenie lub wyłączenie działania programu OSPy (jeśli jest wyłączony, harmonogram nie będzie uruchamiany).

## Zatrzymaj wszystkie stacje
Przycisk „Zatrzymaj wszystkie stacje” służy do natychmiastowego anulowania trwającego programu nawadniania lub aktywnej stacji.

## Wykres bilansu wodnego
Dla każdej włączonej stacji używanej przez program nawadniania wykres u dołu strony głównej pokazuje bieżący bilans wodny. Każdy dzień uwzględnia ewapotranspirację (ETo) skorygowaną współczynnikiem ETo stacji, deszcz, o ile stacja go nie ignoruje, oraz zakończone lub zaplanowane nawadnianie. Szczegóły punktu rozróżniają ETo, deszcz, wkład poszczególnych programów i wynikową sumę dla dni historycznych oraz prognozowanych.

Gdy opcja **Użyj pogody** jest włączona, ETo i deszcz pochodzą od wybranego dostawcy Open-Meteo, CHMI ALADIN lub Stormglass. Klucz API jest wymagany tylko dla Stormglass; Open-Meteo i CHMI nie mogą zależeć od starego klucza Dark Sky. Przy wyłączonej pogodzie używany jest współczynnik ETo stacji i zerowa wartość deszczu. Jeśli danych bilansu nie można wczytać, strona główna wyświetla widoczny komunikat o błędzie, a OSPy zapisuje szczegóły techniczne w dzienniku zamiast pozostawiać pusty wykres bez wyjaśnienia.

## Pomijane przez opóźnienie spowodowane deszczem
Jeśli włączone jest opóźnienie deszczu, wyświetli się „Stłumione przez opóźnienie deszczu”, a wszystkie stacje (z wyjątkiem tych, które na stronie Stacje ustawione są na ignorowanie deszczu) zostaną zablokowane na pewien czas.

## Wykryty deszcz
Jeśli czujnik deszczu jest aktywny, wyświetli się „Tłumiony przez czujnik deszczu” i wszystkie stacje (z wyjątkiem tych, które na stronie Stacje zostały ustawione na ignorowanie deszczu) zostaną zablokowane.

## CPU temp
Temperatura procesora Raspberry pi. Wyświetlaną temperaturę można przełączać pomiędzy C i F.

## CPU użycia
Korzystanie z procesora Raspberry pi. Użycie jest pokazane w %.

## Wersja oprogramowania
Link do repozytorium oprogramowania projektu i numer wersji zainstalowanego oprogramowania.
Stabilne kompilacje z gałęzi `master` używają wersji liczbowej, na przykład `3.0.238`. Kompilacje testowe z gałęzi `beta` pokazują tę samą rewizję z przyrostkiem `-beta`, na przykład `3.0.238-beta`. Przeniesienie tego samego commitu do `master` usuwa przyrostek bez zmiany numeru rewizji.

### Bezpieczna aktualizacja i automatyczne przywracanie

Przed każdą aktualizacją wtyczka System Update najpierw zapisuje ustawienia i tworzy zweryfikowaną kopię bezpieczeństwa. Następnie, jeszcze przed zmianą plików śledzonych przez Git, uruchamia zewnętrzny watchdog. W instalacjach z systemd watchdog działa jako oddzielna usługa tymczasowa i pozostaje aktywny podczas ponownego uruchamiania OSPy. Bez systemd używany jest odłączony proces pomocniczy.

Nowy proces OSPy potwierdza udaną aktualizację dopiero po zapisaniu świeżego sygnału heartbeat harmonogramu i rozpoczęciu przyjmowania połączeń przez interfejs WWW. Jeśli prawidłowy start nie zostanie potwierdzony w ciągu 120 sekund, watchdog automatycznie przywraca poprzedni commit i pierwotną gałąź oraz ponownie uruchamia OSPy. Jeśli watchdoga nie można uruchomić, aktualizacja kończy się przed zmianą śledzonych plików. Wynik działania watchdoga jest również dostępny w Diagnostyce w stanie wtyczki System Update.

System Update wyświetla pełny commit uruchomionej wersji oraz dokładny commit docelowy z wybranego kanału. Za zweryfikowane stabilne wydanie uznaje wyłącznie opisany tag Git w formacie `vX.Y.Z`, którego commit jest osiągalny z `origin/master`. Wiadomość opisanego tagu służy jako krótkie informacje o wydaniu. Lekkie tagi, inne nazwy i tagi spoza `master` nie są oferowane.

Powrót do ostatniego zweryfikowanego stabilnego wydania lub ręczny powrót do starszego commitu najpierw zapisuje ustawienia, tworzy zweryfikowaną kopię bezpieczeństwa i uruchamia ten sam zewnętrzny watchdog co zwykła aktualizacja. Stabilny powrót przełącza gałąź roboczą na `master`. Opiekun projektu tworzy tagi wydań ręcznie dopiero po pomyślnych testach; wtyczka nigdy nie tworzy tagów samodzielnie.

## Zewnętrzny adres IP
Zewnętrzny adres IP dla systemu OSPy (adres Twojego dostawcy połączenia - routera). Testowane na pihrt.com.

## Czas pracy
Czas działania Raspberry pi od momentu włączenia (lub ponownego uruchomienia).

## Diagnostyka
Wiersz **Baza danych** pokazuje również aktywny magazyn ustawień i gotowość SQLite. Ta wersja przejściowa nadal odczytuje i zapisuje istniejące pliki shelve/DBM. Sama kontrola gotowości używa wyłącznie tymczasowej bazy danych w pamięci i nie tworzy pliku ani migracji danych. Jeśli obsługa SQLite w Pythonie jest niedostępna, OSPy nadal używa shelve/DBM, a przyczynę pokazuje tylko jako informację pasywną, a nie awarię systemu.

Po każdym udanym zapisie ustawień OSPy tworzy obok aktywnych plików shelve/DBM zweryfikowaną kopię lustrzaną `options.sqlite3`. Jest ona zapisywana do pliku tymczasowego i zastępowana atomowo dopiero po pomyślnej kontroli schematu, kluczy, wartości i integralności. Podczas uruchamiania OSPy nigdy nie wczytuje ustawień z kopii lustrzanej. Błąd synchronizacji pozostawia wiążący zapis shelve bez zmian i pojawia się jako ostrzeżenie w wierszu **Baza danych**; brakująca kopia oczekuje na następny zapis ustawień.

Podczas uruchamiania OSPy porównuje wiążące wartości shelve z sumami SHA-256 zapisanymi w schemacie 2 kopii lustrzanej. Automatyczne porównanie nie deserializuje wartości pickle z kopii i nigdy nie używa ich do odzyskiwania ani uruchamiania OSPy. Zgodna kopia jest oznaczana jako zweryfikowana; brakujące, zmienione lub nieoczekiwane klucze oraz uszkodzenie sumy kontrolnej lub bazy są zgłaszane jako ostrzeżenie, a shelve pozostaje w użyciu. Kopia schematu 1 z poprzedniej fazy przejściowej nie jest odczytywana i zostaje bezpiecznie zastąpiona przy następnym zapisie ustawień.

Podczas uruchamiania i po każdej udanej wymianie kopii lustrzanej OSPy wykonuje próbne dekodowanie dopiero po zgodności wszystkich kluczy i sum kontrolnych w jednym obrazie tylko do odczytu, a następnie stosuje zwykłą walidację ustawień do zrekonstruowanych wartości SQLite. Zrekonstruowany słownik jest odrzucany i nigdy nie jest przypisywany do działającej konfiguracji. Diagnostyka informuje, czy test odczytu SQLite przeszedł; niepowodzenie pozostaje ostrzeżeniem, a OSPy nadal używa wyłącznie aktywnych ustawień shelve.

Schemat 3 kopii zawiera także manifest z całkowitą liczbą rekordów i sumą kontrolną pełnej posortowanej listy kluczy oraz ich sum. Pozwala to niezależnie wykryć usunięty lub dodany wiersz przed dekodowaniem. OSPy wykonuje i odrzuca pełną próbę odzyskiwania zarówno dla bieżącej kopii SQLite, jak i poprzedniej kopii w katalogu zapasowym. Diagnostyka pokazuje oba wyniki. Uszkodzony lub niedostępny kandydat odzyskiwania nigdy nie zmienia wyboru podczas uruchamiania; shelve/DBM pozostaje wiążące.

Podczas uruchamiania OSPy używa pierwszego niezależnie zweryfikowanego kandydata SQLite wyłącznie do próby odtworzenia w odizolowanym katalogu tymczasowym. Tworzy w nim tymczasową bazę shelve/DBM, ponownie ją otwiera, sprawdza wszystkie ustawienia i porównuje ich serializowane wartości, a następnie usuwa katalog. Aktywna baza ani źródło ustawień startowych nie są zmieniane. Jeśli bieżąca kopia SQLite jest uszkodzona, próba może wykorzystać zweryfikowaną kopię zapasową, podczas gdy działające ustawienia nadal są ładowane z wiążącego shelve. Wiersz **Baza danych** w Diagnostyce pokazuje wynik, źródło i liczbę ustawień.

OSPy dodatkowo jedynie symuluje decyzję awaryjną na wypadek, gdyby wszystkie bazy shelve/DBM były nieprawidłowe. Pierwszeństwo ma niezależnie zweryfikowana bieżąca kopia SQLite; zweryfikowana kopia zapasowa zostałaby wybrana tylko po błędzie bieżącej kopii. Wybrany słownik jest odrzucany i nigdy nie trafia do działających ustawień, więc ten stan nadal nie uruchamia odzyskiwania z SQLite. Diagnostyka pokazuje gotowość, hipotetyczne źródło i liczbę ustawień.

Eksperymentalna opcja **Zezwalaj na awaryjne odzyskiwanie ustawień SQLite** w kategorii **Magazyn ustawień** jest domyślnie wyłączona. Po włączeniu OSPy tworzy jawny atomowy znacznik aktywacji dopiero po niezależnym sprawdzeniu kopii SQLite w schemacie 3; sama zweryfikowana kopia również musi zawierać włączoną opcję, więc ani znacznik, ani baza nie wystarczają osobno. Odzyskiwanie jest podejmowane tylko wtedy, gdy bieżąca, tymczasowa i zapasowa baza shelve/DBM są nieprawidłowe. OSPy najpierw wybiera bieżącą kopię SQLite, w razie potrzeby zweryfikowaną kopię zapasową, odbudowuje i ponownie sprawdza bazę shelve w katalogu tymczasowym, a dopiero potem ją ładuje. Istniejące katalogi bieżący i zapasowy nie są nadpisywane, a zwykły zapis pozostaje w shelve/DBM. Wyłączenie usuwa znacznik przed zapisem ustawień. Diagnostyka i komunikat startowy pokazują użycie lub błąd; po odzyskaniu sprawdź system i utwórz kopię zapasową.

Eksperymentalna opcja **Preferuj zweryfikowany odczyt ustawień SQLite** w kategorii **Magazyn ustawień** jest również domyślnie wyłączona. Po włączeniu OSPy zawsze najpierw ładuje i sprawdza shelve/DBM, porównuje pełny zestaw kluczy i sum kontrolnych SQLite z dokładnie tym wiążącym obrazem oraz niezależnie dekoduje i sprawdza każdą wartość. Dopiero pełna zgodność przypisuje równoważny słownik SQLite do działających ustawień. Brak kopii, różnica, uszkodzenie lub błąd dekodowania pozostawia już załadowane wartości shelve bez przerwy. Zapisy, rotacja katalogów i kopie zapasowe nadal używają wyłącznie shelve/DBM; SQLite pozostaje zweryfikowaną kopią. Diagnostyka pokazuje użycie, wyłączenie lub powrót do shelve.

Eksperymentalna opcja **Wymagaj zweryfikowanego SQLite do zatwierdzania ustawień** w kategorii **Magazyn ustawień** jest domyślnie wyłączona. Po włączeniu nowy katalog ustawień może zastąpić aktywne dane dopiero po pomyślnym zapisaniu i niezależnym sprawdzeniu zarówno tymczasowej bazy shelve/DBM, jak i jej kopii SQLite. Jeśli SQLite jest niedostępne albo zapis lub sprawdzenie nie powiedzie się, OSPy usuwa cały niezatwierdzony katalog tymczasowy, zachowuje poprzednie aktywne ustawienia i czas ostatniego zapisu oraz zgłasza błąd zapisu. Wyłączenie przywraca zgodne zachowanie z pierwszeństwem shelve. Pomyślny ścisły zapis można odczytać zweryfikowaną ścieżką SQLite, ale shelve/DBM pozostaje formatem zapisu i kopii zapasowej. Diagnostyka pokazuje aktywną politykę zatwierdzania.

Diagnostyka zachowuje nieautorytatywny **dowód migracji SQLite**: liczbę kolejnych udanych uruchomień ze zweryfikowanym odczytem oraz kolejnych ścisłych podwójnych zapisów. Błąd zeruje tylko odpowiednią serię i zapisuje czas oraz przyczynę. Osobny, atomowo zapisywany plik stanu nie zawiera ustawień i nigdy nie służy do uruchamiania, odzyskiwania ani wyboru magazynu.

Podczas wczesnego uruchamiania język interfejsu jest nadal najpierw odczytywany z prawidłowej bazy shelve/DBM. Gdy zweryfikowane odczyty SQLite są włączone, bootstrap porównuje każdy klucz i sumę kontrolną z dokładnie tym obrazem shelve i odczytuje z SQLite tylko wartość `lang` dopiero po pełnej zgodności. Brakująca, starsza, różna lub uszkodzona kopia SQLite zawsze bezpiecznie używa języka z shelve. Sprawdzenie brakującej bazy nie tworzy pustego pliku.

Selektor **Tryb magazynu ustawień** grupuje bezpieczne opcje przejściowe. **Zgodny** pozostawia shelve/DBM jako główny magazyn, a SQLite jako opcjonalną kopię lustrzaną. **Weryfikacja** włącza odzyskiwanie awaryjne, zweryfikowany odczyt i ścisły podwójny zapis; nadal nie ustawia SQLite jako głównej bazy. Poszczególne przełączniki pozostają dostępne do zaawansowanego sterowania, a mieszana kombinacja jest automatycznie oznaczana jako **Własne ustawienia zaawansowane**. Istniejące instalacje wyznaczają tryb z zapisanych przełączników bez zmiany ich wartości.

Diagnostyka dodatkowo ocenia pasywną bramkę **Gotowość SQLite primary beta**. Stan Gotowe wymaga trybu Weryfikacja, zweryfikowanej bieżącej kopii lustrzanej, pomyślnych testów odczytu i odzyskiwania bieżącej oraz zapasowej kopii, pomyślnej próby odtworzenia i wyboru awaryjnego, włączonego odzyskiwania awaryjnego, zweryfikowanego odczytu i ścisłego podwójnego zapisu, a także co najmniej pięciu kolejnych zweryfikowanych uruchomień i dwudziestu ścisłych zapisów. Do tego czasu Diagnostyka pokazuje zbieranie dowodów albo blokujące kontrole. Ta bramka nigdy nie przełącza automatycznie magazynu; shelve/DBM pozostaje głównym źródłem.

Przycisk **Diagnostyka** w stopce otwiera stronę administratora do sprawdzania, jak OSPy i jego wtyczki wykorzystują system.

Gdy Diagnostyka wykryje błąd, otwiera czerwone okno z opisem problemu, dostępnymi szczegółami, możliwym rozwiązaniem i odsyłaczem do odpowiedniej strony. Administrator może włączyć to samo okno na stronie głównej przez **Opcje > Diagnostyka > Pokazuj błędy diagnostyczne na stronie głównej**. Okno błędu ma pierwszeństwo przed powiadomieniem o aktualizacji. Wyłączenie tej opcji dotyczy tylko strony głównej; błędy pozostają widoczne w Diagnostyce.

Strona korzysta z rozwijanych sekcji **Stan systemu**, **Wydajność i procesy** oraz **Kontrola zabezpieczeń**. Kliknięcie ciemnego paska rozwija lub zwija sekcję. **Stan systemu** przypisuje każdemu obszarowi działania stan OK, ostrzeżenie, błąd lub nieskonfigurowany. Monitoruje heartbeat harmonogramu, ostatnie udane obliczenie planu i następne uruchomienie, zapisy poleceń wyjściowych, komunikację czujników, dostępność bazy ustawień, wolne miejsce, błędy włączonych wtyczek, gotowość poczty e-mail, pogodę, połączenie internetowe i najnowszą dostępną kopię zapasową. Udany zapis wyjścia potwierdza, że OSPy przekazało żądany stan do sterownika; bez sprzężenia zwrotnego nie potwierdza fizycznego przełączenia przekaźnika.

Ostatni wiersz **Stan systemu operacyjnego** uruchamia w tle odporną na błędy kontrolę systemu Linux i głównego nośnika, a wynik przechowuje przez dziesięć minut. Cały wiersz używa stanów: zielony OK, żółte Ostrzeżenie i czerwone Krytyczne; każda kontrola szczegółowa jest dodatkowo oznaczona jako OK, Ostrzeżenie, Krytyczne lub Informacja. Sprawdza tryb montowania głównego systemu plików, miejsce, i-węzły, mały zsynchronizowany test zapisu i odczytu, dostępne metadane EXT4 i identyfikację karty SD, zasilanie i throttling Raspberry Pi, temperaturę CPU, pamięć, obciążenie, uszkodzone usługi systemd oraz ograniczony fragment dziennika jądra pod kątem błędów MMC, I/O, EXT4, ponownego montowania tylko do odczytu, panic, lockup i braku pamięci. Brakujące polecenia lub uprawnienia są wyświetlane bez zatrzymywania OSPy. Kontrola nie używa sudo i nigdy nie uruchamia fsck ani innej naprawy na zamontowanym głównym systemie plików.

Sekcja **Jak działa OSPy** zawiera interaktywne diagramy programów i harmonogramu, decyzji o uruchomieniu stacji, stacji głównej, pogody, czujników, cyklu życia wtyczek, bezpiecznej aktualizacji, przechowywania ustawień oraz kopii zapasowej i przywracania. Diagram można powiększać, otworzyć na pełnej szerokości, wydrukować albo pobrać jako SVG lub PNG. Węzły z przerywanym obramowaniem otwierają powiązaną stronę OSPy, a osobny przycisk prowadzi do odpowiedniej pomocy. Renderer Mermaid jest zapisany lokalnie w OSPy i nie wymaga Internetu.

Dodatkowe tematy bezpieczeństwa wyjaśniają pełną chronioną ścieżkę żądania WWW, HTTPS i certyfikaty, logowanie z uwierzytelnianiem dwuskładnikowym, sesje z tokenami CSRF i zapamiętywania logowania oraz zabezpieczenie API i czujników. Diagramy rozróżniają uwierzytelnianie, uprawnienia roli i CORS, pokazują ochronę przed atakami brute force oraz informują, że OSPy przechowuje tylko skrót tajnej części długoterminowego tokenu logowania.

Kolejne diagramy obejmują priorytet i współbieżność nawadniania, deszcz i bilans wody, drogę polecenia do sprzętu wyjściowego, role użytkowników, zdarzenia i incydenty, dostarczanie powiadomień, uruchamianie i zamykanie OSPy, zatwierdzanie uprawnień wtyczek, pełny cykl życia czujnika oraz bezpieczne udostępnianie w sieci. Diagram **Czysta instalacja OSPy** przedstawia rzeczywisty bezpieczny instalator od kontroli Linuxa i Pythona przez stabilną gałąź `master`, zależności, SQLite i systemd aż do pierwszego logowania i zmiany wygenerowanego hasła.

Wiersz **Języki** porównuje każdy katalog tłumaczeń z aktualnym szablonem i pokazuje dla każdego języka procent przetłumaczonych oraz dokładną liczbę brakujących ciągów. Pełne tłumaczenie jest zielone, pokrycie co najmniej 80% żółte, a niższe czerwone. Jest to wyłącznie informacja dla opiekunów tłumaczeń: stan języków nie zmienia ogólnego stanu systemu ani nie otwiera okna błędu Diagnostyki.

**Kontrola zabezpieczeń** pasywnie ocenia HTTPS, dostęp anonimowy, uwierzytelnianie dwuskładnikowe, uwierzytelnianie API czujników, ochronę API przed CSRF, CORS, hasło czujników oraz zalecane nagłówki bezpieczeństwa HTTP. Nigdy nie wyświetla hasła czujnika i nie zmienia żadnego ustawienia. Profil **Sieć domowa** traktuje wybrane kompromisy zgodności jako ostrzeżenia, natomiast **Dostęp z Internetu** wymaga szyfrowanego, uwierzytelnionego i ograniczonego dostępu. Każdy wynik zawiera bieżący stan, zalecenie i odsyłacz do odpowiednich ustawień. Odwrotny serwer proxy może dodać nagłówki bezpieczeństwa po opuszczeniu OSPy przez odpowiedź; Diagnostyka podaje tylko to, co może zagwarantować samo OSPy.

Przechwycone błędy operacyjne rdzenia są wyświetlane w **Stanie systemu** jako osobne aktywne problemy. Każdy wpis podaje dotknięty komponent, liczbę wystąpień, ostatnie wystąpienie, przyczynę techniczną i zalecany sposób naprawy. Udana ponowna próba automatycznie usuwa aktywny problem, a pełny traceback pozostaje w dzienniku zdarzeń. Oczekiwane mechanizmy zgodności nie są zgłaszane jako błędy.

Rozwijana sekcja **Historia incydentów** zachowuje maksymalnie 200 ostatnich problemów także po ponownym uruchomieniu OSPy. Można filtrować wszystkie, aktywne, rozwiązane i przerwane restartem incydenty. Powtórzenie tego samego aktywnego problemu zwiększa licznik zamiast tworzyć duplikaty; tabela pokazuje czas otwarcia, ostatniego wystąpienia i rozwiązania. Historia jest zapisywana atomowo w zweryfikowanym pliku JSON o ograniczonym rozmiarze i nie powiela pełnych tracebacków.

Podsumowanie systemu pokazuje bieżące użycie CPU, temperaturę CPU, czas działania systemu, load average, użycie CPU przez proces OSPy, użycie pamięci OSPy, liczbę wątków, informacje o platformie oraz czas ostatniego odświeżenia.

Tabela wtyczek pokazuje wszystkie dostępne wtyczki, czy są uruchomione i włączone, ich własny stan działania, bieżące obciążenie CPU, całkowity czas CPU, liczbę wątków, czas uruchomienia, liczbę restartów oraz dostępne akcje. Wtyczka może opcjonalnie udostępniać funkcję `health()`, która zwraca na przykład `{'status': 'ok', 'summary': '...', 'details': '...'}`; dozwolone stany to `ok`, `warning`, `error` i `unknown`. Starsze wtyczki bez tej funkcji pozostają w pełni zgodne i wyświetlają „brak raportu”. Błąd lub przekroczenie limitu czasu kontroli stanu nie zatrzymuje wtyczki ani strony Diagnostyka. Dane odświeżają się automatycznie, więc stronę można pozostawić otwartą podczas obserwowania obciążenia systemu.

Domyślnie wtyczki są sortowane według bieżącego obciążenia CPU od najwyższego do najniższego. Użyj opcji **Sortuj wtyczki**, aby przełączyć sortowanie według nazwy wtyczki lub całkowitego czasu CPU, gdy potrzebna jest stabilna lista albo wyszukanie długotrwałych odbiorców CPU.

Akcja **Otwórz** otwiera stronę wtyczki. **Restart plugin** restartuje tylko wybraną działającą wtyczkę; nie restartuje całego OSPy.

Jeśli pojawi się ostrzeżenie odświeżania, ostatni automatyczny odczyt z API diagnostyki nie powiódł się albo zwrócił kontrolowany błąd. Istniejące dane mogą pozostać widoczne do następnego udanego odświeżenia, a ostrzeżenie zostanie automatycznie wyczyszczone po udanym odświeżeniu.

----

# Opinie i zgłoszenia (Feedback)
Przycisk **Feedback** w nagłówku, po lewej stronie nazwy systemu, otwiera stronę do zgłaszania błędów, proponowania ulepszeń i zadawania pytań. Strona jest dostępna dla zalogowanych administratorów i użytkowników; przycisk nie jest wyświetlany na stronie logowania.

Wybierz **Bug report**, **Feature request** lub **Question**, a następnie wpisz krótki tytuł i szczegółowy opis. Przycisk **Continue to GitHub** otwiera wstępnie wypełnione nowe Issue w serwisie GitHub. Użytkownik loguje się do GitHuba, sprawdza treść i wysyła ją z poziomu GitHuba. OSPy nie przechowuje tokenu dostępu do GitHuba i nie tworzy Issue przed tym potwierdzeniem.

Opcja dołączenia informacji o systemie jest domyślnie włączona i przed wysłaniem pokazuje dokładny podgląd: wersję i datę OSPy, architekturę, dystrybucję i wersję systemu operacyjnego oraz wersję Pythona. Nazwa systemu OSPy, nazwa operatora, adresy IP i unikatowy identyfikator statystyk użycia nie są dołączane. Wyłącz tę opcję, aby wysłać tylko własny tekst.

Przycisk **View existing reports** otwiera GitHub Issues projektu. **GitHub Discussions** prowadzi bezpośrednio do dyskusji projektu i nadaje się do ogólnych pytań oraz wspólnych pomysłów. Zrzuty ekranu i inne pliki można dołączyć po otwarciu GitHuba.

Formularz korzysta z istniejącego logowania OSPy i ochrony CSRF. Podczas przejścia do GitHuba adres otwartej strony OSPy nie jest wysyłany jako nagłówek HTTP referrer.

----

# Programy
## Dodaj nowy program
Za pomocą przycisku „Dodaj nowy program” tworzymy nowy program planujący.

## Grupy programów
Programy można organizować w rozwijane grupy. Grupy nadają się np. do oddzielenia programów letnich i zimowych, czy też do wyraźnego podziału na części ogrodu.

## Dodaj grupę
Użyj przycisku „Dodaj grupę”, aby utworzyć nową grupę programów.

## Zmień nazwę grupy
Akcja zmiany nazwy grupy zmienia jedynie nazwę grupy. Programy przypisane do grupy zostaną zachowane.

## Włącz lub wyłącz grupę
Akcja WŁ./WYŁ. grupy włącza lub wyłącza jednocześnie wszystkie programy w tej grupie. Nadaje się na przykład do sezonowego przełączania kilku programów.

## Kopiuj grupę
Akcja kopiowania tworzy nową grupę i kopiuje do niej wszystkie programy z oryginalnej grupy. Skopiowane programy są blokowane, więc nie działają, dopóki ich nie sprawdzimy.

## Usuń grupę
Usunięcie grupy wymaga potwierdzenia. Programy z usuniętej grupy zostaną przeniesione do grupy domyślnej.

## Odłóż grupę
Przycisk „Odłóż grupę” obok „Dodaj nowy program” jednorazowo przesuwa najbliższe zaplanowane uruchomienie całej grupy. Wybieramy nową datę i godzinę rozpoczęcia pierwszego programu; przed potwierdzeniem wyświetlany jest podgląd pierwotnego i nowego zakresu czasu. Nowy początek musi być późniejszy od pierwotnego, musi przypadać w przyszłości i można go ustawić maksymalnie 30 dni naprzód.

OSPy wyszukuje najbliższe przyszłe uruchomienie każdego włączonego programu w grupie i przesuwa wszystkie te uruchomienia o tę samą różnicę czasu. Kolejność programów, ich czasy trwania i wzajemne odstępy pozostają zachowane. Na przykład grupę zaplanowaną dzisiaj od 18:00 do 22:00 można odłożyć do jutra na 07:00; przesunięte uruchomienie zakończy się wtedy około 11:00.

Odłożenie nie zmienia zwykłych definicji programów ani ich kolejnych zaplanowanych dni. Tylko najbliższe pierwotne uruchomienie zostaje jednorazowo pominięte, a jego zamiennik działa w nowym czasie. Odłożone programy nadal respektują stan harmonogramu, blokady deszczowe, czujnik deszczu, limity obciążenia wyjść i opóźnienia stacji. Odłożenie jest zapisywane w ustawieniach i pozostaje aktywne po ponownym uruchomieniu usługi OSPy. Dla jednej grupy może istnieć tylko jedno aktywne odłożenie.

Aktywne odłożenie jest pokazane przy grupie jako pierwotny czas, strzałka i nowy czas. Przycisk „Anuluj odłożenie” usuwa je. Jeśli pierwotny czas jeszcze nie nastąpił, zwykłe uruchomienie zostanie przywrócone. Jeśli pierwotny czas już nastąpił, ze względów bezpieczeństwa nie zostanie uruchomiony ponownie; anulowany zostanie tylko bieg zastępczy. Grupy z aktywnym odłożeniem nie można usunąć; najpierw należy anulować odłożenie. Tworzenie i anulowanie odłożenia jest dostępne wyłącznie dla administratora oraz chronione logowaniem i kontrolą CSRF.

## Uruchom teraz
Za pomocą przycisku „Uruchom teraz” uruchamiamy program natychmiast, niezależnie od godziny i daty harmonogramu.

## Edytuj
Przycisk „Edytuj” służy do modyfikacji parametrów już utworzonego programu.

## Kopiuj
Przycisk „Kopiuj” tworzy kopię wybranego programu. Kopiowanie jest domyślnie wyłączone, więc możemy bezpiecznie zmodyfikować je przed użyciem w harmonogramie.

## Przejdź do grupy
Program można przypisać do grupy na stronie edycji programu. Spowoduje to jedynie zmianę jego lokalizacji na stronie Programy.

## Usuń wszystko
Przycisk „Usuń wszystko” po potwierdzeniu usunie wszystkie istniejące programy.

## Włącz lub wyłącz program
Przełącznik „ON/OFF” umożliwia włączenie/wyłączenie utworzonego programu w harmonogramie.

## Ostrzeżenie o kolizji
Podczas zapisywania programu OSPy sprawdza dozwolone programy i szuka nakładania się zaplanowanych uruchomień na tej samej stacji/wyjściu. Jeśli w tym samym czasie zaplanowany jest inny program, na stronie Programy zostanie wyświetlone powiadomienie z nałożeniem się czasu. To tylko ostrzeżenie, program nie zostanie automatycznie zablokowany ani zmodyfikowany.

## Typ harmonogramu
Typ harmonogramu pozwala wybrać odpowiedni typ programu zgodnie z naszymi wymaganiami (wybrane dni, powtórzenia, tygodniowe, niestandardowe i programy oparte na prognozie pogody).

Zmiana typu powoduje zmianę widocznych pól oraz sposobu, w jaki OSPy buduje harmonogram. Po zmianie typu przed zapisaniem należy sprawdzić wszystkie wartości. W harmonogramie graficznym pierwsze kliknięcie wyznacza początek, a drugie koniec przedziału; krzyżyk przy istniejącym przedziale usuwa go. Czasy są interpretowane według lokalnego czasu systemu OSPy.

## Reguły kalendarza
Każdy istniejący program cykliczny można dodatkowo ograniczyć regułami kalendarza. **Dozwolone miesiące** wybiera się pojedynczo albo skrótami: wiosna, lato, jesień, zima i cały rok. **Parzystość dnia kalendarzowego** dopuszcza wszystkie, nieparzyste lub parzyste daty, a pole **Dni miesiąca** przyjmuje wartości od 1 do 31. Reguły łączą się ze zwykłymi dniami tygodnia lub interwałem powtarzania; ustawienia domyślne zachowują dotychczasowy harmonogram.

W polu **Wykluczone terminy** wpisuje się po jednej pozycji w wierszu: dokładną datę (`RRRR-MM-DD`), dokładny zakres włącznie (`RRRR-MM-DD..RRRR-MM-DD`) albo coroczny zakres (`MM-DD..MM-DD`). Zakres roczny może przechodzić przez Nowy Rok. Zablokowane uruchomienie pozostaje widoczne w harmonogramie wraz z powodem. **Nie uruchamiaj w święta państwowe** używa lokalnie zainstalowanego kalendarza świąt. OSPy wykrywa kraj z lokalizacji pogody; inny dwuliterowy kod można podać w **Opcje → Pogoda → Nadpisanie kraju świąt**. Jeśli biblioteka lub kraj są niedostępne, bezpiecznie blokowane są tylko programy z włączonym wykluczaniem świąt; OSPy i pozostałe programy działają dalej.

Sekcja **Przerwy serwisowe** na stronie Programy tworzy nazwane globalne przedziały początku i końca. Nakładające się uruchomienia automatyczne są pokazane jako zablokowane, natomiast **Uruchom teraz** pozostaje dostępne do świadomego testu serwisowego. Przerwy są zachowane po restarcie OSPy.

### Wschód i zachód słońca
Programy oparte na wschodzie lub zachodzie są dostępne tylko wtedy, gdy istniejąca wtyczka **Sunrise and Sunset** jest włączona, obliczenia Astral są aktywne i dostępna jest prawidłowa lokalizacja. Dodatnie lub ujemne przesunięcie minut uruchamia program po albo przed obliczonym zdarzeniem. Najwcześniejszy i najpóźniejszy dozwolony czas ograniczają wynik; uruchomienie poza oknem można przesunąć do najbliższej granicy albo pominąć. Nadal obowiązują czas trwania, pauza, powtórzenia, dni tygodnia i reguły kalendarza. Gdy wtyczka jest niedostępna, OSPy nie zgaduje stałej godziny i zachowuje program do czasu powrotu dostawcy.

### Wybrane dni (proste)
Uruchamia ten sam prosty harmonogram w każdym wybranym dniu tygodnia. Wybierz co najmniej jeden dzień i ustaw pierwsze uruchomienie.

#### Czas rozpoczęcia
Czas rozpoczęcia pierwszego uruchomienia w każdym wybranym dniu.

#### Czas trwania
Czas jednego uruchomienia każdej wybranej stacji, podany w minutach.

#### Powtórz
Włącza dodatkowe uruchomienia w tym samym dniu po zakończeniu pierwszego.

#### Powtórzenia
Liczba dodatkowych uruchomień po pierwszym. Wartość `2` oznacza łącznie trzy uruchomienia.

#### Pauza
Liczba minut między końcem jednego uruchomienia a początkiem następnego powtórzenia.

### Wybrane dni (przedłużone)
Uruchamia ręcznie narysowane przedziały w każdym wybranym dniu tygodnia. Ten typ nadaje się do kilku niezależnych czasów rozpoczęcia i zakończenia w ciągu dnia.

#### Harmonogram
W graficznym wierszu 24-godzinnym dodaj jeden lub więcej przedziałów początku/końca. Te same przedziały są stosowane we wszystkich wybranych dniach.

### Powtórzenie (proste)
Uruchamia prosty harmonogram co określoną liczbę dni; cykl jest zakotwiczony datą początkową, a nie stałymi dniami tygodnia.

#### Przerwa wodna
Liczba dni między aktywnymi dniami. `1` oznacza codziennie, `2` co drugi dzień.

#### Rozpoczęcie w
Liczba dni od dzisiaj do pierwszej aktywnej daty. `0` rozpoczyna cykl dzisiaj.

#### Czas rozpoczęcia
Czas pierwszego uruchomienia w każdym aktywnym dniu.

#### Czas trwania
Czas jednego uruchomienia każdej wybranej stacji, podany w minutach.

#### Powtórz
Włącza dodatkowe uruchomienia w tym samym aktywnym dniu.

#### Powtórzenia
Liczba dodatkowych uruchomień po pierwszym.

#### Pauza
Opóźnienie w minutach między powtarzanymi uruchomieniami.

### Powtórzenie (rozszerzone)
Powtarza graficzny harmonogram dzienny w stałym odstępie liczby dni.

#### Przerwa wodna
Liczba dni między wykonaniami narysowanego harmonogramu.

#### Rozpoczęcie w
Opóźnienie w dniach od dzisiaj do daty zakotwiczającej cykl powtarzania.

#### Harmonogram
Narysuj wszystkie przedziały początku/końca jednego aktywnego dnia. OSPy powtórzy cały zestaw po wybranym odstępie dni.

### Co tydzień (rozszerzony)
Definiuje niezależny harmonogram graficzny dla każdego dnia tygodnia i powtarza cały plan co siedem dni.

#### poniedziałek-niedziela
Rysuj przedziały bezpośrednio w wierszu właściwego dnia. Każdy dzień może zawierać kilka przedziałów albo pozostać pusty.

### Niestandardowe
Definiuje dokładny, wielodniowy cykl powtarzania. Użyj go, gdy prosty lub rozszerzony typ nie może opisać wymaganej kolejności.

#### Przerwa wodna
Długość cyklu powtarzania w dniach. Po ostatnim dniu cyklu harmonogram wraca do Dnia 1.

#### Rozpoczęcie w
Liczba dni od dzisiaj do rozpoczęcia Dnia 1 niestandardowego cyklu.

#### Dzień 1 - Dzień 7
Narysuj niezależne przedziały początku/końca w wyświetlonych dniach cyklu. Przedział jest zapisywany jako liczba minut od początku Dnia 1.

### Co tydzień (prognoza pogody)
Planuje nawadnianie na podstawie bilansu wodnego stacji i prognozy pogody. Wpisane momenty są możliwościami wykonania; OSPy może je pominąć lub skrócić, gdy obliczony niedobór nie wymaga nawadniania.

#### Nawadnianie min
Minimalny niedobór wody w milimetrach, od którego wolno rozpocząć nawadnianie.

#### Nawadnianie maks
Maksymalna ilość wody w milimetrach, którą można dostarczyć jednej stacji w jednym preferowanym momencie wykonania.

#### Uruchom maks
Maksymalna ilość wody w milimetrach, którą można dostarczać bez przerwy, zanim OSPy wstawi pauzę.

#### Stosunek pauzy
Długość pauzy jako procent czasu poprzedniego ciągłego uruchomienia. Na przykład `50%` dodaje pauzę o połowę krótszą od uruchomienia.

#### Preferowane momenty wykonania
Uporządkowana lista tygodniowych możliwości uruchomienia nawadniania pogodowego. Wymagany jest co najmniej jeden moment.

#### Dzień
Dzień tygodnia preferowanej możliwości wykonania.

#### Czas rozpoczęcia
Lokalny czas, w którym OSPy ocenia i ewentualnie rozpoczyna tę możliwość.

#### Priorytet
Względna preferencja między momentami. Wyższa wartość faworyzuje dany moment, gdy nawadnianie można odłożyć.

#### Dodaj - Usuń
Dodaje kolejny preferowany moment albo usuwa wybrany wiersz. Usunięcie wszystkich wierszy pozostawia program bez możliwości uruchomienia.

## Żadnych dostosowań
Żadne modyfikacje nie zostaną zastosowane w tym programie (na przykład skrócenie lub wydłużenie czasu)

## Odcięcie
Jeśli skorygowany czas działania programu będzie krótszy niż ustawiony czas, program zostanie pominięty (na przykład skorygowany czas działania z przedłużenia prognozy pogody lub miesięczna korekta ilości wody i inne rozszerzenia). Czas jest podany w procentach.

## Aktywuj Mistrza
Wszystkie stacje, które mają ustawioną opcję „Aktywuj Master 1/2 według programu”, aktywują Master Station 1/2 zgodnie z tym przypisaniem w programie. Powiadomienie! w przypadku stacji, które mają ustawioną opcję „Aktywuj główną 1/2 według programu”, nie można używać opcji sterowania „jednorazowe uruchomienie” i „instrukcja_wł”. Uruchomi się tylko stacja, a nie stacja główna (1 lub 2)! To ustawienie jest dostępne tylko wtedy, gdy używasz obu stacji głównych!

----

# Uruchom raz

Strona „Uruchom raz” przedstawia listę dozwolonych stacji z polem minuty i sekundy dla każdej. Na tej stronie można jednorazowo przetestować i zapewnić dodatkowe nawadnianie.

## Uruchom teraz
Przycisk aktywuje wszystkie wybrane zaprogramowane stacje.

## Resetuj czas
Przycisk usunie wszystkie zaprogramowane czasy dla wszystkich stacji.

----

# Wtyczki

Na stronie „Wtyczki” możemy konfigurować lub sterować wszystkimi rozszerzeniami w systemie OSPy.

## Zarządzaj

Kliknięcie przycisku „Zarządzaj” spowoduje otwarcie okna menedżera rozszerzeń w OSPy. Wszystkie dostępne rozszerzenia można włączać, wyłączać, instalować z repozytorium itp.

Wtyczka używa pliku `plugin.json` zawierającego nazwę, wersję, opis, autora, stronę domową i licencję. Menedżer wyświetla te metadane, jeśli są dostępne. Dla już zainstalowanych starszych wtyczek bez manifestu zachowana jest zgodność wsteczna, a OSPy odczytuje ich nazwę z `__init__.py`; zasady dotyczące nowych instalacji opisano poniżej.

Manifest może deklarować w liście `dependencies` zależności od innych wtyczek według nazwy ich katalogu. Wymagana zależność musi być zainstalowana i włączona. Opcjonalna zależność nie blokuje wtyczki, ale gdy obie są włączone, OSPy najpierw uruchamia dostawcę. Podczas zatrzymywania używana jest odwrotna kolejność, a cykle zależności nie są uruchamiane. Instalacja zbiorcza może dostarczyć wymaganą zależność w tym samym pliku ZIP; instalacja samej wtyczki zależnej wymaga, aby dostawca był już zainstalowany.

Przed aktywacją OSPy sprawdza zadeklarowane wersje OSPy i Pythona, wymagane moduły Pythona, obsługiwane platformy, dostępność GPIO/I²C oraz konflikty z włączonymi wtyczkami, pinami GPIO lub adresami I²C. Problem blokujący uniemożliwia aktywację, a opcja Włącz wszystko pomija daną wtyczkę. Zarządzanie wtyczkami i Diagnostyka pokazują szczegóły oraz zadeklarowane uprawnienia do sieci, plików, I²C, GPIO, poczty e-mail, podprocesów lub systemu. Uprawnienia informują administratora; nie są izolowanym sandboxem systemu operacyjnego.

Od wersji OSPy 3.0.294 administrator musi jawnie zatwierdzić uprawnienia zadeklarowane przez nowo zainstalowaną wtyczkę, zanim jej kod zostanie uruchomiony. Jednorazowa migracja podczas aktualizacji automatycznie zachowuje zatwierdzenia wszystkich wcześniej zainstalowanych wtyczek, również wyłączonych, dlatego aktualizacja OSPy nie przerywa istniejących instalacji. Niezmieniony lub mniejszy zestaw uprawnień pozostaje zatwierdzony; dodanie uprawnienia blokuje aktualizację ręczną i automatyczną do czasu sprawdzenia i zatwierdzenia nowego zestawu przez administratora. Cofnięcie zatwierdzenia wyłącza wtyczkę. Zatwierdzenie jest przechowywane w OSPy jako decyzja administratora i zapis audytowy; nie tworzy sandboxa systemu operacyjnego.

Nowe wtyczki mogą korzystać ze wspólnego cyklu życia wątków i sygnału zatrzymania OSPy. Podczas wyłączania OSPy najpierw wysyła sygnał zatrzymania, wywołuje istniejącą funkcję `stop()` i czeka maksymalnie pięć sekund na zarejestrowane wątki. Wątki, które nadal działają, są zgłaszane jako błąd w Diagnostyce i uniemożliwiają uruchomienie drugiej kopii wtyczki. Istniejące wtyczki bez tego interfejsu pozostają zgodne.

Przed importem i uruchomieniem wykonywany jest automatyczny test statyczny bez wykonywania kodu wtyczki ani dostępu do sprzętu. Sprawdza katalog, `__init__.py`, składnię i rozmiar źródeł Pythona, opcjonalny manifest oraz, w przypadku wtyczek z manifestem, zadeklarowane funkcje `start()` i `stop()`; starsze wtyczki bez manifestu zachowują dotychczasową zgodność. Dowiązania symboliczne nie są śledzone. Błąd uniemożliwia aktywację, a szczegóły są dostępne w Zarządzaniu wtyczkami i Diagnostyce. Informacje o zgodności, manifeście i wyniku testu są wyświetlane w kontrastowych panelach stanu, czytelnych zarówno dla włączonych, jak i wyłączonych wtyczek.

## Zainstaluj nową wtyczkę

Po kliknięciu przycisku „Zainstaluj nową wtyczkę” otworzy się okno zdalnego repozytorium, w którym możemy wybrać dostępne rozszerzenia do zainstalowania w systemie OSPy oraz zapoznać się z ogólnymi informacjami na temat rozszerzeń.

Przed skopiowaniem plików OSPy bezpiecznie odczytuje `plugin.json` bezpośrednio z pobranego archiwum ZIP i dla każdej wtyczki wyświetla stan zgodności oraz dokładne przyczyny ewentualnego problemu. Niezgodnej wtyczki nie można zainstalować ani ręcznie zaktualizować. Wtyczkę zawierającą tylko ostrzeżenia można zainstalować po ich wyświetleniu. Instalacja zbiorcza instaluje zgodne wtyczki, a niezgodne pomija z podaniem przyczyny. Ta sama kontrola dotyczy własnych plików ZIP, operacji pojedynczych i zbiorczych oraz aktualizacji. Brakujący, nieprawidłowy lub zbyt duży plik `plugin.json` jest błędem podczas nowej instalacji; już zainstalowane starsze wtyczki bez manifestu mogą nadal działać w trybie zgodności wstecznej.

Jeśli wtyczka I2C może używać jednego z kilku alternatywnych adresów, kontrola zgodności traktuje deklarację jako jeden wybieralny zasób, a nie jako jednoczesne zajęcie wszystkich adresów. Instalacja z repozytorium lub własnego pliku ZIP jest dozwolona, gdy pozostaje dostępny odrębny adres. Podczas aktywacji wtyczka zachowuje preferowany adres albo wybiera wolną alternatywę. Jej ustawienia odrzucają adres używany już przez inną włączoną wtyczkę, zachowują wszystkie poprzednie ustawienia i wyświetlają konflikt na czerwonym pasku stanu bez opuszczania strony.

### Wtyczka niestandardowa (ZIP)

OSPy sprawdza cały plik ZIP przed zapisaniem jakiegokolwiek pliku wtyczki. Archiwum musi zawierać co najmniej jeden katalog wtyczki z plikiem `__init__.py` oraz prawidłowym plikiem UTF-8 `plugin.json`, którego `id` odpowiada nazwie katalogu. Wtyczka może również zawierać moduły Python, `README.md` oraz katalogi `templates`, `static`, `script`, `docs`, `i18n` i `data`. Archiwum repozytorium może umieszczać wtyczki w `plugins/`; własne archiwum może zawierać wtyczkę bezpośrednio w katalogu głównym.

Odrzucane są ścieżki bezwzględne lub prowadzące do katalogu nadrzędnego, nieprzenośne nazwy, powielone ścieżki lub identyfikatory wtyczek, dowiązania symboliczne, wpisy specjalne lub szyfrowane oraz uszkodzone archiwa. Limity wynoszą 64 MiB pobranych danych ZIP, 4096 wpisów archiwum, 256 wtyczek, 32 MiB na rozpakowany plik, łącznie 128 MiB rozpakowanych danych i maksymalny współczynnik kompresji 200:1. Instalacja jest atomowa dla każdej wtyczki: pliki są najpierw przygotowywane, istniejący katalog `data` zostaje zachowany, a błąd wymiany lub uruchomienia przywraca poprzednią wersję.
Menedżer rozszerzeń umożliwia zainstalowanie w systemie OSPy własnego rozszerzenia, które nie jest publikowane w zdalnym repozytorium (np. Twoje rozszerzenie osobiste). Za pomocą przycisku „przeglądaj” wybieramy na naszym komputerze żądany plik do zainstalowania w systemie OSPy. Plik rozszerzenia (zip) musi zawierać pełną strukturę rozszerzenia (init, szablony, i18n, readme itp.).

Menedżer wtyczek domyślnie używa stabilnego kanału `master`. Administrator może przełączyć się na testowy kanał `beta`; wybrany kanał jest widoczny w zarządzaniu i instalacji oraz jest używany dla listy, instalacji ręcznych, operacji zbiorczych i aktualizacji automatycznych. Wersje testowe mogą zawierać błędy. Zmiana kanału usuwa pobraną pamięć podręczną poprzedniej gałęzi, a następna kontrola pobiera dane z nowej gałęzi. Po otwarciu strony zainstalowanej wtyczki nad jej zawartością wyświetlana jest nazwa i wersja odczytana z `plugin.json`.

Strona menedżera otwiera się bez oczekiwania na GitHub. Dane repozytorium są ładowane w tle, a podsumowanie u góry pokazuje postęp sprawdzania, błąd, aktualny stan albo liczbę i nazwy dostępnych aktualizacji. Każda nazwa aktualizacji prowadzi bezpośrednio do odpowiedniej wtyczki.

Zgodność, zatwierdzenie uprawnień, metadane manifestu i test przed aktywacją są zwinięte dla każdej wtyczki w sekcji **Szczegóły techniczne**. Kontrola repozytorium uruchamia się automatycznie tylko wtedy, gdy nie ma jeszcze danych repozytorium; samo włączenie lub wyłączenie wtyczki jej nie powtarza. **Zatwierdź wszystkie uprawnienia** po jednym potwierdzeniu zapisuje aktualnie zadeklarowane uprawnienia wszystkich zainstalowanych wtyczek. **Aktualizuj wszystko** potwierdza wyświetlone źródło i aktualizuje tylko zainstalowane wtyczki, dla których wykryto nową wersję.

### Github (https://github.com/martinpihrt/OSPy-plugins/archive/master.zip)
W powyższej lokalizacji znajduje się repozytorium dostępnych rozszerzeń dla systemu OSPy.

Instalacja lub aktualizacja rozszerzenia uruchamia kod z wybranego źródła. OSPy wyświetli adres URL repozytorium i poprosi o potwierdzenie przed instalacją lub aktualizacją. Akcja Pobierz zmiany podczas łączenia się ze zdalnym repozytorium wyświetla komunikat o trwającym sprawdzaniu.

## Wyłącz wszystko
Przycisk wyłącza wszystkie zainstalowane rozszerzenia.

## Włącz wszystko
Przycisk włącza wszystkie zainstalowane rozszerzenia.

## Włącz sprawdzanie aktualizacji
Gdy przycisk jest aktywny, po godzinie automatycznie sprawdzana jest dostępność nowej wersji rozszerzenia w zdalnym repozytorium. Gdy dostępna będzie nowa wersja, obok rozszerzenia pojawi się komunikat „aktualizacja”.

## Załaduj zmiany
Przycisk pobiera najnowszą listę dostępnych zmian z repozytorium zdalnych rozszerzeń.

## Zmiany
Przycisk otwiera przegląd dostępnych zmian rozszerzeń i informacje o aktualizacji.

## Automatyczne aktualizacje
Gdy przycisk jest aktywny, rozszerzenie zostanie automatycznie zaktualizowane po udostępnieniu nowej zgodnej wersji. Niezgodna nowa wersja nie zostanie zainstalowana automatycznie, a menedżer wyświetli przyczynę. Ostrzeżenie: OSPy stale się rozwija i jeśli nastąpi poważna zmiana w OSPy, a użytkownik nie zaktualizuje OSPy, rozszerzenie może nie działać po aktualizacji. Zawsze najpierw aktualizuj OSPy, a potem wszystkie rozszerzenia!

----

# Zaloguj
Za pomocą strony "Zaloguj" możemy przeglądać wszystkie logi zapisane w systemie OSPy. Liczbę rekordów ustawia się na stronie „Ustawienia”.

## Dziennik zdarzeń
Dziennik zdarzeń jest historią operacyjną i audytową oddzieloną zarówno od dziennika pracy stacji, jak i technicznego dziennika debugowania. Rejestruje ingerencje w nawadnianie i zablokowane uruchomienia, zmiany konfiguracji, zdarzenia użytkowników i zabezpieczeń, operacje systemu i wtyczek oraz zdarzenia lub stany czujników. Każdy wpis zawiera datę, godzinę, poziom, kategorię, temat i szczegóły. Poziom jest również oznaczony kolorem: informacja na niebiesko, powodzenie na zielono, ostrzeżenie na pomarańczowo, błąd na czerwono, a zdarzenie krytyczne na ciemnoczerwono. Selektor **Kategoria zdarzeń** pozwala wyświetlić wszystkie zdarzenia albo jedną kategorię. Eksport `events.csv` zawiera kolumny Date, Time, Level, Category, Subject i Status. Te elementy sterujące nie wpływają na istniejące logowanie debugowania ani na jego plik `events.log`.

Ten sam dziennik audytowy zapisuje operacje zmieniające stan wykonane przez uwierzytelnione API, w tym sterowanie stacjami i programami, zmiany konfiguracji, czyszczenie dziennika oraz operacje systemowe. Nieudane uwierzytelnienie API i czasowa blokada prób brute-force pojawiają się w kategorii **Użytkownicy i zabezpieczenia**. Zwykłe odczyty API ani każde udane uwierzytelnienie Basic nie są zapisywane, aby częsty ruch API nie zapełniał dziennika.

## Pobierz dziennik jako
Link „Pobierz zapis w formacie Excel log.csv” umożliwia zapisanie zapisu przebiegu nawadniania w postaci pliku csv (program Excel) na komputerze.
* Struktura tabeli jest następująca: Data, Godzina rozpoczęcia, Strefa, Czas trwania, Program. Daty oddzielamy przecinkiem.
* Przykład: 2019-08-12 05:00:00 Filtrowanie 60:00 Filtrowanie

Link „Pobierz dziennik w formacie dziennika Excel e-mail.csv.” pozwala na zapisanie historii wysłanych e-maili na komputerze w postaci pliku csv (program Excel).
* Struktura tabeli jest następująca: Data, Godzina, Temat, Treść, Status. Daty oddzielamy przecinkiem.
* Przykład: 2019-08-12 06:00:04 Wysłano SYSTEM DOMOWY Zakończono podlewanie-> Program: Filtracja , Stacja: Filtracja , Start: 2019-08-12 05:00:00 , Czas trwania: 60:00 , Woda-> Ilość wody w zbiorniku: Poziom: 170 cm (90 %), Ping: 95 cm, Objętość: 1,28 m3, Temperatura DS1-DS6-> PIWNICA: 21,1 ℃ POMPA: 33,5 ℃ KOCIOŁ: 26,6 ℃ WEWNĄTRZ: 22,1 ℃ STUDNIA: 12,2 ℃

## Wyczyść dziennik
Naciśnięcie przycisku „Wyczyść dziennik” spowoduje usunięcie wszystkich zapisów przebiegu nawadniania. Akcja nie podlega zwrotowi.

## Usuń e-mail z rekordem
Po naciśnięciu przycisku „Usuń rekord e-maili” wszystkie zapisy wysłanych e-maili zostaną usunięte z systemu. Akcja nie podlega zwrotowi.

----

# Ustawienia
Na stronie „Ustawienia” możemy modyfikować ustawienia całego systemu OSPy.
Strona zawiera kilka zwijanych sekcji. Kliknij pasek, aby otworzyć lub zamknąć żądaną sekcję.

### Pokaż podpowiedzi

* Kliknij przycisk „Pokaż pomoc”, aby pokazać lub ukryć informacje o każdej opcji.

### Nazwa systemu
Nazewnictwo systemów jest przydatne podczas pracy z wieloma systemami OSPy.

* Wprowadź unikalną opisową nazwę systemu.
* Kliknij przycisk „Potwierdź zmiany” u dołu strony, aby zapisać zmiany.

Domyślna nazwa systemu to „OpenSprinkler Pi” i będzie ona wyświetlana w nagłówku każdej strony w celu łatwej identyfikacji systemu.

### Motyw systemowy
Określa wygląd GUI. Na liście dostępnych jest kilka motywów (tryb zielony, tryb czarno-biały...)

### Zegar 24-godzinny
Opcja czasu 24-godzinnego umożliwia wybór pomiędzy międzynarodowym formatem 24-godzinnym, czasami nazywanym czasem wojskowym, a formatem 12-godzinnym AM/PM.

* Odznacz pole i wybierz format 12-godzinny AM/PM.
* Kliknij przycisk „Potwierdź zmiany” u dołu strony, aby zapisać zmiany.

Zostaniesz przekierowany na stronę główną, a zegar będzie w wybranym formacie.

### HTTP Adres IP
Adres IP serwera HTTP/S. Adres IPv4 lub IPv6 (pojawi się dopiero po ponownym uruchomieniu). Wartość domyślna to 0.0.0.0.

#### Informacje o numerze portu
Numer portu HTTP/S jest częścią adresu internetowego.
Port 80 to domyślny numer dla stron internetowych i jako taki może nie być uwzględniany przy wprowadzaniu adresu URL w pasku adresu przeglądarki. Wiele serwerów internetowych domyślnie używa portu 80.
Jeśli uruchomisz inny serwer na tym samym Raspberry Pi co OSPy i użyjesz tego samego numeru portu, wystąpi konflikt i OSPy może się nie uruchomić.
Możesz uniknąć konfliktu, zmieniając numer portu OSPy na stronie Opcje na inny, np. 8080. Jeśli zmienisz numer portu używanego przez OSPy, będziesz musiał podać ten numer poprzedzony dwukropkiem w adresie URL interfejsu internetowego OSPy. Na przykład:
[URL Raspberry pi]: 8080

### HTTP/S port
Numer portu HTTP/S jest częścią adresu internetowego. Port 80 to domyślny numer dla stron internetowych.

* Kliknij pole tekstowe obok opcji portu HTTP/S.
* Wpisz numer portu, którego chcesz używać, np. 8080.
* Kliknij przycisk „Potwierdź zmiany” u dołu strony.

Powrócisz do strony głównej. System uruchamia się ponownie, ale w interfejsie internetowym nie jest widoczna żadna informacja o ponownym uruchomieniu. Poczekaj co najmniej 60 sekund, następnie dodaj nowy numer portu do adresu URL Pi poprzedzonego dwukropkiem (:) i spróbuj ponownie połączyć się z OSPy.

### Pokaż wtyczki na stronie głównej
Jeśli chcemy wyświetlić zmierzone dane z rozszerzenia (wiatr, temperatura, poziom...) pod wykresem na stronie początkowej (strona główna) zaznacz pole. Jeśli nie chcemy wyświetlać danych z rozszerzenia, odznaczamy to pole.
* Uwaga: aby dane wyświetlały się poprawnie konieczne jest włączenie i prawidłowe ustawienie rozszerzenia.

Wtyczka może użyć `showOnTimeline`, aby przypisać wartość na żywo do konkretnej stacji. OSPy odświeża ją co trzy sekundy obok stanu działającej stacji, również dla stacji głównych i trybu ręcznego. Wartość znika po zatrzymaniu stacji lub wyczyszczeniu jej przez wtyczkę; wyświetlane dane nie zmieniają sterowania wyjściami ani harmonogramu.

### Pokaż czujniki w domu
Jeżeli chcemy wyświetlić zmierzone dane z czujników pod wykresem na stronie początkowej (strona główna) zaznaczamy pole. Jeżeli nie chcemy wyświetlać danych z czujników odznaczamy to pole.
* Uwaga: aby dane były wyświetlane poprawnie, konieczne jest włączenie i prawidłowe ustawienie czujników.

### Język systemu
Wybierając język możemy zmienić język używany w interfejsie WWW.

* Kliknij strzałkę w dół po prawej stronie pola języka, aby wyświetlić listę dostępnych języków.
* Kliknij język, którego chcesz używać w interfejsie.
* Kliknij przycisk „Potwierdź zmiany” u dołu strony.

Oprogramowanie uruchomi się ponownie i po kilku sekundach wyświetli się interfejs w wybranym języku.

### Pokaż zdjęcia na stacjach
Zaznacz to pole, aby wyświetlać obrazy stacji na stronie głównej i stronie stacji.

## Pogoda
Sekcja pogody dostarcza wspólne dane prognozy dla OSPy i rozszerzeń dostosowujących nawadnianie. Wszystkie odbiorniki używają dostawcy wybranego w Ustawieniach, więc nie trzeba konfigurować go osobno w każdym rozszerzeniu.

### Użyj Pogody
Włącz lub wyłącz pobieranie pogody od wybranego dostawcy.

### Dostawca pogody
**Open-Meteo – model automatyczny** wybiera odpowiedni dostępny model bez klucza API. **CHMI ALADIN przez Open-Meteo** wymusza model ALADIN tam, gdzie jest dostępny. **Stormglass** zachowuje dotychczasową usługę i wymaga własnego klucza API. Open-Meteo jest przeznaczone do użytku niekomercyjnego zgodnie z warunkami usługi, a OSPy wskazuje źródło obok prognozy.

Po aktualizacji starszej instalacji zapisany klucz Stormglass pozostawia wybraną usługę Stormglass. Instalacja bez klucza przechodzi na Open-Meteo. Podczas chwilowej awarii usługi ostatnie poprawne dane pozostają widoczne; OSPy nie przełącza się bez wiedzy użytkownika na innego dostawcę.

### Klucz API Storm Glass
Wymagany tylko po wybraniu Stormglass jako dostawcy.

### Lokalizacja
Nazwa miasta lub kod pocztowy. OpenStreetMap ustala lokalizację dla wybranego dostawcy pogody.

Przycisk **Wybierz na mapie** otwiera mapę dostosowaną do obsługi dotykowej; kliknij dokładny punkt pogody i potwierdź wybór. **Użyj lokalizacji urządzenia** może ustawić znacznik z przeglądarki po udzieleniu zgody. Po zapisaniu Ustawień szerokość i długość geograficzna są nadrzędną lokalizacją pogody; ręczna zmiana pola Lokalizacja przywraca wyszukiwanie nazwy przez OpenStreetMap. Pod stanem współrzędnych strona główna pokazuje trzy karty prognozy: teraz, około +3 i +6 godzin, z lokalnymi ikonami, temperaturą i opadem. Szczegóły podają źródło danych i czas aktualizacji.

Ikony prognozy obejmują wszystkie stany pogody WMO, w tym mgłę, mżawkę, opady marznące, przelotny deszcz i śnieg, burze oraz grad. Dla nieba bezchmurnego, przeważnie bezchmurnego i częściowo zachmurzonego stosowane są oddzielne warianty ze słońcem lub księżycem zgodnie z wartością dnia/nocy dostawcy.

## Użytkownicy
Aby zwiększyć bezpieczeństwo, zalecamy zmianę hasła systemowego OSPy i nazwy użytkownika z domyślnego „admin”. W razie potrzeby możesz także wyłączyć wymaganie hasła.

* Kliknij trójkąt po lewej stronie paska oznaczonego „Użytkownicy”, aby rozwinąć sekcję.
* Zaznacz pole „Brak hasła”, jeśli masz bardzo dobry powód, aby wyłączyć ochronę hasłem i nazwą. System nie będzie już wymagał logowania użytkownika. Wszystkie sekcje będą dostępne.
* Wpisz swoją nazwę użytkownika.
* Wpisz swoje aktualne hasło.
* Wpisz nowe hasło w polach „Nowe hasło” i „Potwierdź hasło”.
* Kliknij przycisk „Potwierdź zmiany” u dołu strony.

Powrócisz do strony głównej. Nowe hasło i nazwa będą wymagane przy następnym logowaniu.

### Wyłącz zabezpieczenia
Jeśli pole „Wyłącz zabezpieczenia” jest zaznaczone, umożliwimy anonimowym użytkownikom bez hasła dostęp do systemu.

### Nazwa użytkownika
Wpisz swoją nazwę użytkownika w polu tekstowym. To jest „admin” w przypadku świeżej instalacji.

### Aktualne hasło
Wpisz swoje aktualne hasło w polu tekstowym.

### Nowe hasło
Wpisz nowe hasło w polu „Nowe hasło”.

### Potwierdź hasło
W polu „Potwierdź hasło” wpisz takie samo nowe hasło jak w polu „Nowe hasło”.

### Dodatkowi użytkownicy
Responsywna administracja użytkownikami pokazuje wbudowanego głównego administratora oraz wszystkie dodatkowe konta z rolą, notatką i stanem 2FA. Administrator może utworzyć, edytować lub usunąć konto oraz zresetować jego 2FA. Podczas edycji puste pole nowego hasła zachowuje dotychczasowe hasło.

Wbudowany główny administrator nadal korzysta z dotychczasowych globalnych ustawień 2FA OSPy. Każde dodatkowe konto może niezależnie skonfigurować TOTP lub weryfikację e-mail przez **Zabezpieczenia konta** w nagłówku strony. Starsze konta pozostają ważne i rozpoczynają z wyłączonym 2FA. Administrator może zresetować utracone powiązanie 2FA, ale nie widzi sekretu ani kodów zapasowych użytkownika.

## Bezpieczeństwo

### Tworzy ochronę
Akcje zmieniające ustawienia lub stan systemu mają formę interfejsu internetowego chronionego tokenem. Jeśli strona jest otwarta przez dłuższy czas lub upłynął limit czasu sesji przeglądarki, załaduj stronę ponownie i spróbuj ponownie.

### Użyj dostępu HTTPS
W przypadku, gdy skonfigurowaliśmy serwer OSPy pod kątem większego bezpieczeństwa transmisji danych przy użyciu certyfikatu SSL, zaznacz pole „Użyj dostępu HTTPS”. Jeżeli zaznaczona jest opcja "Użyj dostępu HTTPS" i serwer nie jest ustawiony poprawnie, OSPy uruchomi się jako niezabezpieczony serwer http.

Wybór HTTPS po stronie serwera jest teraz jednoznaczny: własny certyfikat ma priorytet, w przeciwnym razie używany jest Let’s Encrypt; włączenie obu opcji nie powoduje już cichego przejścia na HTTP.

### Nazwa domeny
Certyfikat znajduje się w systemie w katalogach „/etc/letsencrypt/live/” nazwa domeny „/fullchain.pem” i „/etc/letsencrypt/live/” nazwa domeny „/privkey.pem”. Certyfikat należy zainstalować ręcznie w systemie (Linux) za pomocą narzędzia „Certbot” (użycie https zostanie odzwierciedlone w OSPy dopiero po ponownym uruchomieniu OSPy).
* Procedurę instalacji Usługi Certyfikacji można znaleźć w pliku pomocy „Readme” lub na Githubie.

### Używaj protokołu HTTPS z Certbotem
Certyfikat SSL korzystający z urzędu certyfikacji Let's Encrypt.
Certbot (https://certbot.eff.org/) i Let's Encrypt (https://letsencrypt.org/).

```bash
sudo apt-get install certbot
```

```bash
certbot --version
```

```bash
sudo certbot certonly --standalone -d your_domain_name
```

```bash
sudo certbot renew
```

```bash
sudo cp /etc/letsencrypt/live/your.domain.com/fullchain.pem /home/pi/OSPy/ssl
```

```bash
sudo cp /etc/letsencrypt/live/your.domain.com/privkey.pem /home/pi/OSPy/ssl
```

```bash
sudo service ospy restart
```

### Użyj własnego dostępu HTTPS
Jeżeli w ustawieniach OSPy wybrano opcję "Użyj niestandardowego dostępu HTTPS", należy umieścić pliki: fullchain.pem i privkey.pem w katalogu ssl w lokalizacji OSPy. Ostrzeżenie: należy uruchomić ponownie OSPy.
```bash
sudo openssl req -new -newkey rsa:4096 -x509 -sha256 -days 3650 -nodes -out fullchain.pem -keyout privkey.pem
```
Drugim sposobem jest użycie przycisku „generuj” znajdującego się w zakładce certyfikat SSL.

### Źródło API obsługujące CORS
Ta opcja ustawia nagłówek „Access-Control-Allow-Origin”, którego interfejs API używa dla klientów działających w przeglądarce. Wartość `*` pozwala na dowolne źródło, można określić jedno źródło, na przykład `https://example.com`, wiele źródeł oddzielonych przecinkiem lub pozostaw pole puste, a nagłówki CORS nie zostaną wysłane. Nie zastępuje uwierzytelniania API; określa jedynie, które źródła sieciowe mogą czytać odpowiedzi API.

### Włącz API JSONP
Ta opcja włącza starszy parametr `callback` dla odpowiedzi API JSONP. Pozostaw tę opcję wyłączoną, chyba że wymaga tego stara integracja. Wspólni klienci API powinni używać JSON z CORS.

### Zapamiętane loginy do przeglądarki
Strona logowania może zapamiętać przeglądarkę za pomocą długoterminowego losowego tokena zapisanego w bezpiecznym pliku cookie. OSPy przechowuje tylko skrót tego tokena, a nie hasło użytkownika. Użyj przycisku Anuluj, aby usunąć wszystkie zapisane loginy w przeglądarkach; przeglądarki, których to dotyczy, muszą zalogować się ponownie przy użyciu hasła.

## Czujniki
Sekcja czujnika zawiera ustawienia zabezpieczeń czujnika.

### Hasło przesyłania oprogramowania sprzętowego
Hasło do wgrania oprogramowania z OSPy do czujnika (dla wszystkich używanych czujników - to samo hasło musi być użyte w opcjach czujnika.)

## Skonfiguruj stacje
Sekcja „Skonfiguruj stacje” zawiera ustawienia ogólne, które wpływają na planowanie i łączenie stacji.

### Użycie
Określa, w jaki sposób przebiegi stacji mogą się nakładać. „0” oznacza brak limitu użycia, więc stacje mogą działać jednocześnie, jeśli ich programy się pokrywają. „1” zawsze oznacza jedną stację na raz, jeśli każda stacja ma użycie „1”. Wyższa wartość pozwala na jednoczesną pracę wielu stacji, jeśli suma ich wykorzystania nie przekracza ustawionego limitu.

To ustawienie ma również wpływ na wstawienie pauzy pomiędzy stacjami.

#### Informacje o trybach sekwencyjnych i współbieżnych
* Tryb sekwencyjny jest używany głównie wtedy, gdy źródło wody nie może zasilać wielu odgałęzień jednocześnie. Przykład: przy maksymalnym wykorzystaniu „1” i wykorzystaniu stacji „1”, stacja 3 musi zakończyć pracę, zanim będzie mogła zostać uruchomiona stacja 4.
* Tryb współbieżny jest używany, gdy źródło wody może obsłużyć wiele odgałęzień jednocześnie. Przykład: przy maksymalnym wykorzystaniu „0” stacje 2, 3 i 4 mogą pracować jednocześnie, jeśli ich programy nakładają się.

### Liczba wyjść
Całkowita liczba dostępnych wyjść to 8 wyjść plus wyjścia z kart rozszerzeń. Można ustawić większą liczbę wyjść niż rzeczywista liczba wyjść fizycznych, tworząc w ten sposób wyjścia wirtualne.

### Przerwa między sekcjami
Przerwa wstawiana pomiędzy sekwencyjnie uruchamianymi stacjami, gdy program planujący nie może ich uruchomić w tym samym czasie, w sekundach od 0 do 3600. Nie powoduje to przesunięcia stacji względem stacji głównej.

Przykład: przy maksymalnym użyciu „1” i użyciu stacji „1”, wartość „30” uruchomi następną sekcję 30 sekund po zakończeniu poprzedniej sekcji.

### Minimalny czas działania
Pomija przerwę pomiędzy stacjami, jeśli poprzedni przebieg był krótszy niż ta wartość, w sekundach od 0 do 86400.

Przykład: z pauzą „30” i minimalnym czasem pracy „10”, stacja, która działała tylko przez 5 sekund, nie wymusi 30-sekundowej pauzy.

## Skonfiguruj Mistrza
Sekcja „Skonfiguruj Mistrza” wybiera stację główną 1, stację główną 2 i przesunięcia czasowe używane, gdy stacja główna jest aktywowana. Stacja główna to zwykle pompa lub główny zawór doprowadzający wodę.

Stacja główna będzie używana tylko dla stacji, które mają ją ustawioną na stronie Stacje lub dla programów, które wybierają stację główną 1 lub 2 dla stacji ustawionych na „Aktywuj stację główną 1/2 według programu”.

### Stacja główna
Wybór pierwszej stacji głównej, np. pompy lub zaworu głównego.

### Opanuj dwie stacje
Wybór drugiej stacji głównej, na przykład drugiej pompy lub innego źródła wody.

### Aktywuj przekaźnik
Jeśli zaznaczone, przekaźnik zostanie również aktywowany jako wyjście główne.

### Przesunięcie startu sekcji głównej
Stacja główna 1 przesunięcie czasu włączenia zasilania od uruchomienia stacji, w sekundach pomiędzy -1800 a +1800. Wartości ujemne uruchamiają master wcześniej, wartości dodatnie później.

Przykład: `-10` uruchamia stację główną 10 sekund przed stacją. „+10” uruchamia go 10 sekund po stacji.

### Przesunięcie wyłączenia sekcji głównej
Przesunięcie czasu wyłączenia stacji głównej 1 od końca stacji, w sekundach pomiędzy -1800 a +1800. Wartości ujemne spowodują wcześniejsze wyłączenie stacji głównej, wartości dodatnie sprawią, że będzie ona działać dłużej.

Przykład: `-5` wyłącza stację główną na 5 sekund przed końcem stacji. „+20” wyłącza go 20 sekund po zakończeniu stacji.

### Przesunięcie startu sekcji głównej 2
Przesunięcie czasowe załączenia stacji głównej 2 w stosunku do uruchomienia stacji. Działa tak samo, jak przesunięcie początku stacji głównej, ale tylko dla stacji głównej 2.

### Przesunięcie wyłączenia sekcji głównej 2
Przesunięcie czasu wyłączenia stacji głównej 2 względem końca stacji. Działa tak samo, jak przesunięcie wyłączenia stacji głównej, ale tylko dla stacji głównej 2.

## Czujnik deszczu
Ustawia typ przełącznika czujnika deszczu. Jeśli korzystasz z Raspberry Pi i chcesz podłączyć czujnik deszczu bezpośrednio do pinów GPIO, użyj pinów 8 i 6 (masa).

### Użyj czujnika
Zaznacz pole „Użyj czujnika”, aby włączyć czujnik deszczu.

### Normalnie otwarte
Zaznacz pole „Normalnie otwarte”, jeśli czujnik jest normalnie otwarty bez deszczu, w przeciwnym razie odznacz to pole. Informacje o typie przełącznika można znaleźć w instrukcji obsługi czujnika deszczu.

### Ustaw opóźnienie deszczu
Po włączeniu czujnika deszczu ustawiane jest opóźnienie deszczu (jest to przydatne np. w przypadku blokowania programów na czas dłuższy niż zapewnia czujnik deszczu).

### Czas opóźnienia w przypadku deszczu
Czas opóźnienia deszczu (w godzinach), od 0 do 500.

## Rejestrowanie
Włącz rejestrowanie przebiegu i ustaw liczbę rekordów, które chcesz zachować. Włącz rejestrację wysłanych e-maili i ustaw liczbę rekordów, które chcesz przechowywać.

### Włącz dziennik uruchomień
Zaznacz pole „Włącz dziennik uruchomień”. Spowoduje to włączenie rejestrowania i historii nawadniania na osi czasu na stronie głównej. Nagrywaj wszystkie przebiegi stacji – pamiętaj, że wielokrotne zapisywanie na karcie SD może skrócić jej żywotność.

### Maksymalna liczba wpisów biegu
Wpisz liczbę wpisów, które chcesz zapisać w logu. Ustaw liczbę obejmującą rozsądną ilość czasu, na przykład tydzień lub miesiąc. Zależy to od liczby posiadanych programów i stacji. Przy każdym uruchomieniu stacji będzie jeden wpis. 0 = brak limitu.

### Włącz dziennik e-mail
Zaznacz pole „Włącz dziennik e-mail”. Spowoduje to włączenie rejestrowania i historii nawadniania pocztą elektroniczną.

### Maksymalna liczba wpisów biegu
Wpisz liczbę wpisów, które chcesz zapisać w logu. Ustaw liczbę obejmującą rozsądną ilość czasu, na przykład tydzień lub miesiąc. Zależy to od liczby posiadanych programów i stacji. Dla każdego e-maila będzie jeden rekord. 0 = brak limitu.

### Włącz dziennik zdarzeń
Włącz dziennik zdarzeń (czujnik deszczu, opóźnienie opadów, serwer, zewnętrzny adres IP Internetu...)

### Maksymalna liczba wpisów biegu
Liczba rekordów zdarzeń do zapisania na dysku, 0 = bez limitu.

### Włącz dziennik debugowania
Kliknij „Włącz dziennik debugowania”, aby zapisać wszystkie wewnętrzne operacje w OSPy do pliku w celu lepszego debugowania. * Uwaga: * zbyt częste zapisywanie danych do pliku może spowodować uszkodzenie karty SD lub zmniejszenie jej pojemności (pamięci) po długim czasie. Wszystkie operacje (w tym ze wszystkich rozszerzeń) są wymienione.

## Uruchom ponownie system
Sekcja „Ponowne uruchomienie systemu” zawiera przyciski służące do ponownego uruchomienia oprogramowania, ponownego uruchomienia sprzętu, wyłączenia sprzętu i przywrócenia wszystkich ustawień do wartości domyślnych.

### Uruchom ponownie
Przycisk „Uruchom ponownie” powoduje jedynie ponowne uruchomienie oprogramowania. Jest to szybki, wymuszony sposób na wdrożenie zmian w oprogramowaniu.

### Uruchom ponownie
Przycisk „Uruchom ponownie” powoduje ponowne uruchomienie Raspberry Pi. Trwa to dłużej, ale powoduje pełne ponowne uruchomienie systemu.

### Wyłączenie
Przycisk „Wyłączenie” wyłącza zasilanie sprzętu Raspberry Pi.

### Domyślne
Przycisk „Domyślne” wyczyści wszystkie ustawienia użytkownika i przywróci domyślną czystą instalację OSPy.
* Wszystkie ustawienia można też usunąć ręcznie w OSPy (odnajdujemy w systemie folder ospy/data i usuwamy wszystkie pliki z tego folderu).

## Kopia zapasowa systemu
Jeśli chcemy wykonać kopię zapasową wszystkich ustawień naszego systemu nawadniania OSPy lub przenieść ustawienia do innego systemu OSPy, używamy przycisku „Pobierz”, a następnie „Prześlij”.

### Pobierz
Przycisk „Pobierz” służy do pobrania pliku konfiguracyjnego na komputer w celu późniejszego wykorzystania lub przywrócenia systemu OSPy. Zapisywany jest nie tylko plik bazy danych (options.db), ale także folder stacji, w którym przechowywane są obrazy stacji. Jednocześnie zapisywany jest plik dziennika zdarzeń.log (jeśli istnieje). Wszystko jest przechowywane w pliku zip (przykład: ospy_backup_systemname_4.12.2020_18-40-20.zip). Z łatwością możemy zidentyfikować, z jakiego systemu OSPy pochodzi kopia zapasowa. Folder SSL, w którym znajduje się certyfikat, ze względów bezpieczeństwa nie jest zapisywany w pliku zip kopii zapasowej!

### Prześlij
Przycisk Prześlij umożliwia wstawienie i przywrócenie OSPy (na przykład podczas ponownej instalacji Linuksa). Przesłany plik musi być plikiem ZIP! W pliku muszą znajdować się następujące ścieżki i pliki.

```bash
*.zip folder:
ospy-backup.json
ospy/data/default/options.db.*
ospy/data/backup/options.db.*
ospy/data/events.log
ospy/images/stations/station1.png
ospy/images/stations/station1_thumbnail.png
```
Lub obrazy innych stacji w tym samym formacie.

Nowe kopie zapasowe zawierają plik `ospy-backup.json` z formatem kopii, wersją OSPy, czasem utworzenia oraz rozmiarem i sumą SHA-256 każdego pliku. Archiwum zawiera bazę ustawień OSPy, dane dziennika zdarzeń systemowych i obrazy stacji. Prywatne klucze SSL, kod wtyczek i pamięć podręczna Pythona są celowo pomijane; katalogi danych wtyczek nadal obsługuje osobna wtyczka OSPy package Backup. Przed przywróceniem OSPy odrzuca niebezpieczne ścieżki ZIP, dowiązania, zaszyfrowane lub zduplikowane wpisy, nadmierny rozmiar albo kompresję oraz pliki poza `ospy/data/` i `ospy/images/stations/`. Limity wynoszą 50 000 wpisów i 512 MB po rozpakowaniu; plik większy niż 1 MB nie może przekraczać współczynnika kompresji 200:1, a skonfigurowany limit przesyłania może być niższy. Każdy plik jest sprawdzany według manifestu i rozpakowywany do katalogu tymczasowego. Następnie OSPy automatycznie tworzy kopię bezpieczeństwa bieżącego stanu, atomowo zastępuje dane i uruchamia się ponownie. Starsze kopie OSPy bez manifestu są nadal obsługiwane jako starszy format zawierający tylko dane i przechodzą te same kontrole ścieżek oraz rozmiaru ZIP.

Format kopii 2 zapisuje główny backend ustawień, tryb przechowywania i schemat SQLite. Przed archiwizacją aktywnych ustawień OSPy zapisuje oczekujące zmiany i blokuje równoległe zapisy ustawień. Baza SQLite jest kopiowana transakcyjnie przez SQLite Backup API, a migawka jest niezależnie sprawdzana pod kątem integralności, schematu, manifestu rekordów i sum kontrolnych wartości. Przywracanie powtarza tę kontrolę logiczną po rozpakowaniu i odrzuca migawkę, której deklarowany tryb, schemat lub liczba ustawień nie są zgodne. Kopie z manifestem formatu 1 oraz starsze kopie bez manifestu pozostają możliwe do przywrócenia.
Aktywne sesje internetowe nie są zapisywane ani przywracane; po przywróceniu należy zalogować się ponownie.
OSPy przechowuje na urządzeniu dziesięć najnowszych systemowych kopii bezpieczeństwa. Są one wyświetlane w Opcjach, skąd wybrane archiwum można pobrać, a następnie przywrócić za pomocą funkcji Prześlij.
Kopia systemowa zawiera dane logowania i ustawienia bezpieczeństwa, dlatego pobrane archiwa należy przechowywać w bezpiecznym miejscu.

## Certyfikat SSL
Jeśli posiadamy własny certyfikat bezpieczeństwa SSL (https) (fullchain.pem i privkey.pem) możemy go tutaj załadować za pomocą formularza.

## Wygeneruj
Jeżeli chcemy wygenerować certyfikat SSL należy wcisnąć przycisk „generuj”. Certyfikat zostanie wygenerowany w katalogu ssl. Następnie w ustawieniach/zabezpieczeniach zaznaczamy opcję „własny HTTPS” i następnie restartujemy OSPy.

### Prześlij
Przycisk „Prześlij” wysyła załączone pliki (fullchain.pem i privkey.pem) do folderu ssl w katalogu OSPy.

----

# Stacja
Na stronie "Stacja" ustawiamy nazwy stacji, właściwości dotyczące zużycia wody, sterowanie stacjami głównymi.

## Stacja
Automatyczne numerowanie w celu oznaczania stacji. Na przykład 1 = stacja 1, 2 = stacja 2...

## Imię
Niestandardowe nazewnictwo stacji w celu lepszej identyfikacji w systemie, np. „trawnik”.

## Użycie
Ustaw współbieżność (0) lub sekwencję (>=1) dla niektórych stacji. Więcej o współbieżności lub sekwencji w tekście powyżej w sekcji „Ustawienia / O trybach sekwencyjnych i współbieżnych”.

## Nawadnianie
Ilość wody na godzinę w mm, która zostanie spryskana przez zraszacze na tej stacji. Używany w programach pogodowych. Aby zmierzyć tę wartość, warto kupić na przykład plastikowy deszczomierz.

* Odnosi się do czasu wymaganego, aby dana ilość wody przeniknęła do określonego rodzaju gleby. Ogólnie rzecz biorąc, stopień wchłaniania gleby o lżejszej strukturze (piaszczystej) jest większy niż gleby o cięższej strukturze (gliniastej). Jednak nawadnianie tryskaczowe dużą ilością wody może prowadzić do spływu powierzchniowego nawet na glebach piaszczystych. Na szybkość wchłaniania nawadnianej gleby wpływa wiele czynników, takich jak tekstura gleby, struktura gleby, zagęszczenie, materia organiczna, gleby warstwowe, sole glebowe, jakość wody, osady w wodzie do nawadniania itp.

## Magazyn
Ilość wody, jaką gleba może zmagazynować powyżej poziomu 0. Używana w programach pogodowych.

* Odnosi się do ilości wilgoci w glebie lub zawartości wody zatrzymanej w glebie po odpłynięciu nadmiaru wody i zmniejszeniu szybkości ruchu w dół. Zwykle ma to miejsce 2-3 dni po deszczu lub nawadnianiu wcześniejszych gleb o jednolitej teksturze i strukturze.

## Współczynnik ETo
Współczynnik używany do mnożenia współczynnika ETo dla programów opartych na pogodzie. Wartość powyżej 1 należy stosować w przypadku gleby słonecznej/suchej, wartość poniżej 1 w przypadku gleby zacienionej/mokrej.

* Rodzaj gleby

Gleby mają różne właściwości, które czynią je wyjątkowymi. Znajomość rodzaju gleby pomoże Ci określić jej mocne i słabe strony. Chociaż gleba składa się z wielu elementów, należy zacząć od rodzaju gleby. Wystarczy monitorować skład cząstek gleby. OSPy pozwala użytkownikom określić rodzaj gleby dla każdej strefy (stacji), co pozwala na dokładniejsze i wydajniejsze obliczenia nawadniania. Różne rodzaje gleby różnie reagują na wodę; gleby gliniaste mają tendencję do drenażu, podczas gdy gleby gliniaste mogą zatrzymywać wodę przez długi czas itp. Ilość wody zawartej w glebie po odpłynięciu nadmiaru wody oraz zdolność gleby do zatrzymywania wody określa się jako pojemność polową (mierzoną w calach lub milimetrach).

### Test butelki
Jak znaleźć przybliżone proporcje piasku, mułu i gliny? Jest to prosty test, który da ci ogólne pojęcie o proporcjach piasku, mułu i gliny obecnych w glebie. Do butelki wsyp 5 cm ziemi i zalej ją wodą.
Dobrze wymieszaj wodę z ziemią, odłóż butelkę na bok i nie dotykaj jej przez godzinę. Po godzinie woda stanie się przejrzysta i zobaczysz, że większe cząstki opadły:

- Kawałki materii organicznej mogą unosić się na powierzchni wody
- Na wierzchu znajduje się warstwa gliny.
Jeśli woda nadal nie jest przejrzysta, dzieje się tak dlatego, że niektóre drobniejsze gliny są nadal zmieszane z wodą
- Na środku jest warstwa błota
- Na dnie znajduje się warstwa piasku

* Zmierz głębokość piasku, mułu i gliny i oszacuj ich przybliżony stosunek.

Glebę tworzą trzy następujące rodzaje cząstek: glina, piasek i muł. Większość gleb stanowi kombinację tych trzech cząstek, ale rodzaj cząstek, który dominuje, decyduje o wielu właściwościach gleby. Stosunek tych rozmiarów określa rodzaj gleby: glina, glina, glina gliniasta, glina ilasta itp.

* Idealna gleba to 40% piasku, 40% mułu i 20% gliny. Ta mieszanina nazywana jest gliną. W tym celu wykorzystuje się to, co najlepsze z każdego rodzaju cząstek gleby. Dobrze odprowadza wodę i umożliwia przenikanie powietrza do gleby jak piasek, ale dobrze zatrzymuje wilgoć i jest żyzna jak muł i glina.

## Regulacja balansu
Zwiększ lub zmniejsz bilans wodny dla programów opartych na pogodzie (jeśli nie jest ustawiony na 0).

## Połączono
Jeśli mamy podłączoną stację (jest ona fizycznie podłączona) i chcemy z niej skorzystać (widać to w wyborze w programach, na stronie głównej...), zaznaczamy „Połączono”. Jeśli nie korzystamy ze stacji i nie chcemy jej publikować w systemie OSPy, pozostawiamy odznaczenie „Połączono”. Jeżeli stacja pełni w systemie funkcję „stacja główna” lub „2 stacje główne”, nie można jej zaznaczyć ani odznaczyć (dezaktywować) w tabeli.
Stacja główna jest przypisana w ustawieniach systemowych „Ustawienia / ustawienia stacji głównej”.

## Ignoruj deszcz
Jeśli dla danej stacji zaznaczymy opcję „Ignoruj deszcz”, stacja zostanie aktywowana zgodnie z programem niezależnie od tego, czy ustawione jest opóźnienie deszczu lub czy czujnik deszczu wykryje deszcz. Tę opcję wykorzystamy np. w szklarni, gdzie nie pada deszcz i trzeba ją regularnie podlewać. lub np. rozpocząć filtrację basenu, którą czyścimy także bez względu na to, czy pada deszcz.

## NA głównym?
### Nieużywany
Żadna stacja główna nie będzie używana (jeśli aktywowana zostanie określona stacja, stacja główna nie zostanie aktywowana).
### WŁ. Główne
Jeśli wymagamy, aby po uruchomieniu określonej stacji została aktywowana także stacja główna (na przykład pompa lub główny zawór wody), wybierz pozycję „NA głównym?”.
### WŁ. Główne 2
Jeśli wymagamy, aby po uruchomieniu określonej stacji została aktywowana także druga stacja główna (na przykład druga pompa lub inne źródło wody), wybierz pozycję „NA głównym 2?”.
### WŁ. Główny program 1/2
Jeśli chcemy aktywować stację główną lub drugą stację główną, wybieramy w programie pozycję „Aktywuj Master 1/2 według programu”. Dla programu można wówczas wybrać, która stacja główna ma być używana dla tej stacji (przykład: program 1 steruje stacjami 1-4 i stacją główną 5. Program 2 steruje stacjami 1-4 i druga stacja główna 6).

## Notatki
Notatki służą do obsługi systemu OSPy. Można na przykład zauważyć: jaki rodzaj el. zawór, zraszacz itp. jakie zastosowaliśmy w systemie.

## Obraz
Po kliknięciu w okienko otwiera się strona, na której możesz wgrać własny obraz do stacji.

----

# Czujniki
Na stronie „Czujniki” możemy dodawać lub usuwać czujniki pełniące różne funkcje w systemie OSPy. OSPy obsługuje obecnie czujniki z witryn pihrt.com i Shelly.com.

## Dodaj nowy czujnik (z Pihrt.com)
Przycisk „Dodaj nowy czujnik” doda nowy czujnik do systemu. Ustawienia czujnika są wymienione poniżej w sekcji „Parametry czujnika”.

## Parametry czujnika
W czujnikach stosowane są dwa rodzaje komunikacji:
* Bezprzewodowy (radiowy) - czujnik radiowy ID
* Network (Wi-Fi/LAN) - MAC address, IP address
Możesz wybierać spośród różnych typów czujników:
* Suchy kontakt
* Detektor nieszczelności
* Wilgoć
* Ruch
* Temperatura
* Styk wieloczujnikowy
* Multisensor leak detector
* Wilgotność z wieloma czujnikami
* Ruch wielosensorowy
* Temperatura wieloczujnikowa
* Ultrasonografia wielosensorowa
* Wieloczujnikowy pomiar wilgotności gleby

### Włącz czujnik
Włącz lub wyłącz ten czujnik.

### Nazwa czujnika
Wprowadź nazwę czujnika. Nazwy czujników muszą być niezerowe i unikalne.

### Typ czujnika
Wybierz typ czujnika.

#### Suchy kontakt
* Otwórz programy Zaznacz, które programy chcesz uruchomić.
* Lub zatrzymaj działające stacje w harmonogramie.
* Zamknięte programy Zaznacz żądane programy do uruchomienia.
* Lub zatrzymaj działające stacje w harmonogramie.

#### Detektor nieszczelności
* Czułość (0-100%) Przekroczenie tego poziomu powoduje aktywację programów wysokich.
* Czas stabilizacji (mm:ss) Po upływie tego ustawionego czasu czujka nie będzie reagować na zmianę.
* Mało programów Zaznacz żądane programy do uruchomienia.
* Wysoki poziom programów Zaznacz żądane programy do uruchomienia.

#### Wilgoć
* Poziom niski (0-100%) Przekroczenie tego poziomu aktywuje programy niskiego poziomu.
* Mało programów Zaznacz żądane programy do uruchomienia.
* Poziom wysoki (0-100%) Po przekroczeniu tego poziomu aktywowany zostanie program(y) wysoki.
* Wysoki poziom programów Zaznacz żądane programy do uruchomienia.

#### Ruch
* Program(y) Zaznacz żądane programy do uruchomienia.

#### Temperatura
* Niski poziom (0-100°C/°F) Po przekroczeniu tego poziomu zostaną aktywowane programy niskiego poziomu.
* Mało programów Zaznacz żądane programy do uruchomienia.
* Poziom wysoki (0-100°C/°F) Po przekroczeniu tego poziomu zostaną aktywowane programy wysokiego poziomu.
* Wysoki poziom programów Zaznacz żądane programy do uruchomienia.
W przypadku temperatury wyświetlane są stopnie Celsjusza lub stopnie Fahrenheita, w zależności od ustawienia temperatury na stronie tytułowej (w prawym dolnym rogu) (jednostki można zmienić klikając na temperaturę).

#### Ultradźwiękowe
* Odległość od czujnika ultradźwiękowego (na górze) do minimalnego poziomu wody w zbiorniku.
* Odległość od czujnika ultradźwiękowego (na górze) do maksymalnego poziomu wody w zbiorniku.
* Minimalny poziom wody w zbiorniku (od dna zbiornika) dla raportu.
* Średnica cylindra do obliczenia objętości.
* Display in liters or m3.
* Zatrzymaj stacje, jeśli poziom wody jest minimalny.
* Czas opóźnienia (w godzinach).
* Zatrzymaj stacje, jeśli czujnik ultradźwiękowy ma usterkę.
* Zatrzymaj te stacje w harmonogramie.
* Regulacja maksymalnego poziomu wody.
* Maksymalny utrzymywany poziom wody.
* Maksymalny czas aktywacji.
* Minimalny utrzymywany poziom wody.
* Wyjście do regulacji.

#### Wilgotność gleby
* Sonda xx steruje programem (wybierz program, na który chcesz wpływać za pomocą sondy 1-16 z listy programów).
* Skalibruj sondę xx na 100% (wprowadź poziom napięcia w woltach, aby skalibrować sondę przy wilgotności 100%).
* Skalibruj sondę xx dla 0% (wprowadź poziom napięcia w woltach, aby skalibrować sondę przy wilgotności 0%).

### Typ komunikacji
Wybierz typ komunikacji dla czujnika.
#### Radia
Wprowadź identyfikator czujnika radiowego. Identyfikator czujnika musi być różny od zera i unikalny.

#### Wi-Fi / LAN
* Wprowadź adres MAC czujnika. Przykład: aa: bb: cc: dd: ee: ff
* Wprowadź adres IP czujnika. Przykład: 192.168.88.10

### Częstotliwość próbkowania
Wprowadź czas próbkowania w minutach i sekundach (mm:ss).

### Próbki dziennika
Włącz rejestrowanie próbek.

### Rejestruj zdarzenia
Włącz rejestrowanie zdarzeń.

### Magazyn dziennika czujnika i źródło historii
Definicje i ustawienia czujników nadal są zapisywane w opcjach OSPy, a istniejące instalacje domyślnie nadal używają dotychczasowych lokalnych plików JSON z próbkami, zdarzeniami i danymi wykresu. Gdy opcjonalna wtyczka Database Connector jest uruchomiona, włączona i połączona z odpowiadającą bazą danych, w edytorze czujnika można wybrać zapis do lokalnego JSON, przez Database Connector albo do obu miejsc. Źródło używane przez stronę dziennika, wykres i eksporty CSV wybiera się niezależnie. Database Connector nie jest wymaganą zależnością: niedostępna wtyczka lub baza danych nie zatrzymuje czujników i nie zeruje wcześniej zapisanego wyboru.

Rekordy bazy danych używają trwałego identyfikatora dziennika czujnika i pierwotnego czasu pomiaru, a zmienne pola czujnika są zapisywane jako ładunek JSON zakodowany w Base64. OSPy najpierw umieszcza operacje bazy danych w trwałej kolejce jądra o ograniczonym rozmiarze, a osobny wątek w tle dostarcza je bez oczekiwania timera czujników na MySQL i bez przekazywania operacji do drugiej kolejki wtyczki. Oczekujące zapisy i znaczniki późniejszego usunięcia zdalnych danych przetrwają restart OSPy. Jeśli w trybie wyłącznie bazodanowym rekord nie może zostać przyjęty do kolejki jądra, OSPy zapisuje go w dotychczasowym lokalnym formacie JSON, oznacza go osobno bez zmiany tego formatu i ponownie umieszcza w kolejce po jej odzyskaniu. Istniejące ustawienie liczby wpisów czujnika steruje również przechowywaniem w bazie. Czyszczenie historii zawsze usuwa lokalne dane zastępcze JSON i umieszcza zdalne czyszczenie w kolejce, gdy baza służy do zapisu lub wyświetlania. Usunięcie czujnika jest kontynuowane dopiero po trwałym zapisaniu znacznika zdalnego usunięcia; znacznik pozostaje do czasu dostępności bazy danych.

### Wydarzenia SMS/e-mail
Włącz wysyłanie wiadomości e-mail w przypadku wystąpienia zdarzenia. Dla tej funkcji wymagane jest rozszerzenie powiadomień e-mail!

### Notatki
Tutaj możemy zrobić swoje notatki.

## Usuń wszystkie czujniki
Przycisk „Usuń wszystkie czujniki” spowoduje usunięcie wszystkich dodanych czujników w systemie.

----

## Dodaj nowy czujnik (z Shelly.com)
Czujniki Shelly można zintegrować z OSPy za pomocą rozszerzenia „shelly cloud integrator”, w którym podłączamy dostępne urządzenia (albo przez chmurę Shelly.com, albo w sieci lokalnej).
Możemy następnie wyszukać te urządzenia w OSPy w sekcji czujnik/wyszukiwanie. W OSPy możemy wykorzystać pomiary np. zużycia, napięcia, stanu wyjścia itp.

----

#  Pomoc
Na stronie "Pomoc" znajdziemy dokumentację wszystkich rozszerzeń, systemowych OSP, zmian systemowych, dostępu do API, interfejsu webowego.
Pływająca ikona PDF otwiera wersję do druku aktualnie wyświetlanego artykułu bez nawigacji OSPy. W oknie drukowania przeglądarki można zapisać artykuł jako plik PDF.

## OSPy
### Readme
Główna dokumentacja OSPy, instalacja systemu, podłączenie płytki, licencje.

### Changelog
Zmiany w systemie OSPy lub w rozszerzeniach

### Programs
Wewnętrznie wszystkie programy utrzymują harmonogram, który można bezpośrednio edytować (podobnie jak program niestandardowy).
Dla łatwiejszej obsługi stworzono następujące typy programów.
Każdy program może być jednym z tych typów. Wreszcie każdy program można również napisać jako program niestandardowy.<br/>

Prog/type_data  |             0                |     1          |      2         |     3         |      4         |     5
             --:|:--                           |:--             |:--             |:--            |:--             |
DAYS_SIMPLE     |start_time                    |duration        |repeat pause    |repeat times   |list days to run|
REPEAT_SIMPLE   |start_time                    |duration        |repeat pause    |repeat times   |repeat days     |start_date
DAYS_ADVANCED   |list of intervals [start, end]|list days to run|                |               |                |
REPEAT_ADVANCED |list of intervals [start, end]|repeat days     |                |               |                |
WEEKLY_ADVANCED |list of intervals [start, end]|                |                |               |                |
CUSTOM          |list of intervals [start, end]|                |                |               |                |
WEEKLY_WEATHER  |                              |                |                |               |                |

set_days_simple start_min, duration_min, pause_min, repeat_times, [days]
set_repeat_simple start_min, duration_min, pause_min, repeat_times, repeat_days, start_date
set_days_advanced [schedule], [days]
set_repeat_advanced [schedule], repeat_days, start_date
set_weekly_advanced [schedule]
set_weekly_weather  irrigation_min, irrigation_max, run_max, pause_min, pems

### Web Interface Guide - Czech
Pomoc dotycząca interfejsu sieciowego w języku czeskim.

### Web Interface Guide - English
Pomoc dotycząca interfejsu internetowego w języku angielskim.

### Web Interface Guide - German
Pomoc dotycząca interfejsu sieciowego w języku niemieckim.

### Web Interface Guide - Polish
Pomoc dotycząca interfejsu WWW w języku polskim.

### Web Interface Guide - Russian
Pomoc dotycząca interfejsu sieciowego w języku rosyjskim.

### Web Interface Guide - Serbian
Pomoc dotycząca interfejsu internetowego w języku serbskim.

### Web Interface Guide - Slovak
Pomoc dotycząca interfejsu internetowego w języku słowackim.

## API
### Readme
W przypadku nowoczesnych przeglądarek internetowych zaleca się zbudowanie interfejsu API w oparciu o zasadę CRUD przy użyciu JSON jako formatu kontenera danych.

### Szczegóły
Mapowanie metody HTTP/s.

## Wtyczki
Aktualna podstawowa struktura wtyczki jest następująca:

```text
plugins/
└── plugin_name/
    ├── data/
    ├── docs/
    ├── static/
    ├── script/
    ├── templates/
    ├── __init__.py
    ├── plugin.json
    └── README.md
```

Wymienione katalogi i plik `README.md` są opcjonalne. Nowe lub aktualizowane wtyczki rozpowszechniane do instalacji muszą zawierać `__init__.py` oraz prawidłowy plik UTF-8 `plugin.json`, którego `id` odpowiada nazwie katalogu. Już zainstalowane starsze wtyczki bez manifestu pozostają obsługiwane w trybie zgodności wstecznej.

Pliki statyczne są dostępne pod `/plugins/plugin_name/static/...`. Pliki skryptów są dostępne pod `/plugins/plugin_name/script/...`; strona wtyczki może wczytać własny JavaScript, aby wywoływać API OSPy i aktualizować widok. Wszystkie pliki `*.md` w katalogu `docs` są wyświetlane w Pomocy. Plik `README.md`, jeśli istnieje, jest pierwszą pozycją Pomocy i może być również używany jako opis wtyczki.

### Dostępne rozszerzenia:

* Statystyki użytkowania (anonimowe statystyki dotyczące wykorzystania systemu OSPy)
* Wyświetlacz LCD (wyświetlacz LCD 16x2 znaki podłączony poprzez magistralę I2C)
* Monitor ciśnienia (monitorowanie ciśnienia w rurociągu - zabezpieczenie pompy)
* Powiadomienia głosowe (powiadomienia dźwiękowe - odtwarzanie plików mp3)
* Test wyjścia impulsowego (test wyjścia - używany do znalezienia określonego zaworu w ziemi)
* Button Control (sterowanie systemem OSPy za pomocą 8 przycisków - służy do ręcznego uruchamiania programów)
* Sterowanie CLI (zdalne sterowanie urządzeniami peryferyjnymi za pomocą poleceń URL - np. gniazd RF)
* Kontroler systemu
* Monitor napięcia i temperatury (pomiar napięcia i temperatury za pomocą magistrali I2C)
* Powiadomienia zdalne (wysyłanie danych do zdalnego serwera za pomocą PHP)
* Informacje o systemie (informacje o systemie OSPy i Linux)
* Monitor temperatury i wilgotności powietrza (pomiar temperatury 6x DS18B20 i wilgotności DHT11 za pomocą magistrali I2C)
* Monitor prędkości wiatru (pomiar prędkości wiatru za pomocą magistrali I2C)
* Opóźnienie spowodowane deszczem zależne od pogody
* Test przekaźnika (testuje przekaźnik pompy głównej)
* Monitor UPS (monitoruje awarię zasilania systemu, wysyła e-mail i zamyka system Linux)
* Licznik zużycia wody (wirtualny licznik przepływu wody oparty na obliczeniach pracy stacji głównej)
* Modem SMS (zdalne sterowanie za pomocą modemu SMS i USB)
* Przykłady sygnalizacji (przykład powiadomień „sygnałowych” w systemie OSPy)
* Powiadomienia e-mailowe (wysyłanie wiadomości e-mail z systemu - niektóre inne rozszerzenia również korzystają z tego rozszerzenia, np.: Monitor prędkości wiatru, Monitor ciśnienia, Monitor temperatury i wilgotności powietrza...)
* Zdalna kontrola FTP (uproszczona zdalna kontrola OSPy przy użyciu serwera z PHP i FTP)
* Aktualizacja systemu (użyj tego rozszerzenia, aby łatwo zaktualizować system OSPy z GIThub zamiast poleceń systemowych)
* Wodomierz (pomiar przepływu wodomierzem z wyjściem impulsowym z wykorzystaniem magistrali I2C)
  Water Meter v1.1.1 mierzy w sposób ciągły w jednosekundowych odstępach i odświeża oddzielny przegląd co sekundę. Przegląd pokazuje bieżące l/s, odpowiadające l/min, zużycie w bieżącej minucie i godzinie, zużycie całkowite oraz wykres przepływu. Ustawienia sterują lokalnym rejestrowaniem JSON i opcjonalnym SQL, wyświetlanym źródłem, odstępem w sekundach, pomijaniem zerowego przepływu i maksymalną liczbą rekordów, gdzie 0 oznacza brak limitu. Opcjonalna wartość Home pokazuje `bieżące l/s (bieżące l/min)`, a mobilne API v1 udostępnia karty na żywo i ograniczoną historię z wybranego źródła. Licznik jest odczytywany bezpośrednio z rejestrów PCF8583 0x01–0x03; błąd konfiguracji lub pomiaru zamyka magistralę, automatycznie ponawia inicjalizację i jest widoczny w przeglądzie.
* Energy Meter
  Energy Meter v1.0.1 monitoruje dowolną liczbę trójfazowych liczników Shelly Pro 3EM i Shelly 3EM-63T Gen3. Domyślne i zalecane połączenie odczytuje urządzenie bezpośrednio w sieci lokalnej według adresu IP lub nazwy DNS bez chmury i dostępu do Internetu; alternatywnie dane z pamięci podręcznej może dostarczać skonfigurowana i uruchomiona wtyczka Shelly Cloud Integration. Każdy licznik otrzymuje rolę przyłącza sieciowego, produkcji solarnej, odbiornika lub licznika pomocniczego, a jego kierunek można odwrócić. Przegląd rozdziela pobór z sieci i oddawanie do sieci, pokazuje L1–L3 i sumy, dziś, wczoraj, miesiąc i rok, koszty, przychód z oddawania energii, historię, wykresy i CSV. Przy licznikach sieci i fotowoltaiki oblicza zużycie domu, autokonsumpcję, niezależność energetyczną i oszczędność; samo oddawanie energii do sieci nigdy nie jest oznaczane jako produkcja. Atomowo zapisane liczniki kontynuują pracę po restarcie OSPy i bezpiecznie rozpoznają reset lub wymianę licznika. Ceny i taryfy czasowe są zapisywane w każdym przedziale, historia może korzystać z lokalnego JSON, SQL przez Database Connector albo obu magazynów, a dane są dostępne na Home, w diagnostyce i przez mobilne API.
* Monitor kamery internetowej (robi zdjęcia z kamery internetowej USB)
* Poziom wody Netatmo zależny od pogody (ustawianie ilości wody do nawadniania ze stacji pogodowej Netatmo)
* Direct 16 wyjść przekaźnikowych (za pomocą tego rozszerzenia możemy sterować 16 przekaźnikami (stacjami) podłączonymi bezpośrednio do Raspberry Pi, ale niektóre inne rozszerzenia nie będą dostępne)
* MQTT (raportowanie stanu OSPy przy użyciu protokołu MQTT, sterowanie stacją poprzez MQTT...)
* Informacje o debugowaniu systemu (informacja o tym, co dzieje się w systemie OSPy, jeśli w ustawieniach mamy włączone debugowanie "Włącz debugowanie", to tutaj w rozszerzeniu wyświetla się zapisany rekord)
* Poziom wody zależny od pogody (ustawianie ilości wody do nawadniania na podstawie prognozy pogody)
* Czas rzeczywisty i czas NTP (rozszerzenie ustawiające czas systemowy - czas Linux i HW RTC z serwera NTP, HW RTC wykorzystuje magistralę I2C)
* Zbiornik na wodę (pomiar poziomu wody za pomocą ultradźwięków - np. w studni z wykorzystaniem magistrali I2C)
* Miesięczny Poziom Wody (ustawienie ilości wody na poszczególne miesiące)
* Zwiększacz ciśnienia (zwiększanie ciśnienia w pompie przed uruchomieniem programów)
* Monitor ping (pomiar awarii sieci)
* Przełącznik temperatury (regulator temperatury umożliwiający 3 niezależne strefy)
* Ogrzewanie basenu (regulacja temperatury basenu zgodnie z ogrzewaniem słonecznym)
* Czytnik poczty e-mail (kontrola OSPy za pomocą wiadomości e-mail)
* Stacje pogodowe (wyświetlanie wartości z innych rozszerzeń w stylu wskazówek zegara) wersja 1.0
* Bot telegramowy (komunikuj się z OSPy za pomocą aplikacji telegram.org)
* Otwarcie drzwi (otwarcie zamka drzwi lub bramy przesuwnej)
* Stacja głosowa (powiadomienia dźwiękowe na podstawie zdarzeń na stacji - odtwarzanie plików wav i mp3)
* Sterowanie żaluzjami (to rozszerzenie wysyła przykłady poprzez REST API do przekaźników Wi-Fi firmy Shelly lub podobnych przekaźników)
* Monitor szybkości połączenia internetowego (odpowiedź, pobieranie, wysyłanie)
* Powiadomienia E-mail SSL (wysyłanie wiadomości e-mail z systemu - niektóre inne rozszerzenia również korzystają z tego rozszerzenia, np.: Monitor Prędkości Wiatru, Monitor Ciśnienia, Monitor Temperatury i Wilgotności Powietrza...) Rozszerzenie to jest nowocześniejszą odmianą oryginalnego rozszerzenia Powiadomienia E-mail (połączenie poprzez warstwę SSL).
* Wschód i zachód słońca (obliczanie danych astronomicznych, np. wschodu i zachodu słońca. Na podstawie tych obliczeń umożliwia późniejsze uruchamianie programów).
* Kocioł PV (ogrzewanie kotła z sieci dystrybucyjnej lub elektrowni PV).
* Kamery IP (umożliwia monitorowanie z kamer IP. Jako podgląd JPEG, obraz GIF lub strumień MJPEG z kamery).
* CHMI (umożliwia odczyt aktualnej pogody z radaru pogodowego CHMI i ustawienie zgodnie z nim opóźnienia czasowego. Jednocześnie wyświetla stan pogody RGB na mapie sprzętowej).
* Dlatego (domyślna wtyczka do tworzenia innych nowych wtyczek. Wtyczka nie robi nic nadzwyczajnego, ale wyjaśnia, jak to działa).
* Kreator etykiet (tworzenie kodów EAN i QR).
* Skaner IP (wyszukaj adresy IP i MAC w sieci).
* Database Connector (połączenie z bazą danych w celu przechowywania danych z czujników).
* Kopia zapasowa OSPy (kopia zapasowa katalogu danych ze wszystkich rozszerzeń do plików zip).
* MQTT Home Assistant (integracja z HASS przy użyciu MQTT).
* Integracja z Shelly Cloud (pobieranie stanów z chmury producenta urządzenia Shelly).
* Zbiorniki z pętlą prądową Mmonitor (pomiar poziomu z 4 czujników).
* Network Ping Monitor (monitorowanie dostępności 3 urządzeń w sieci).
* Weather Dashboard (wyświetlanie wartości z innych rozszerzeń w stylu wskazówek zegara) wersja 2.0
* Thermostat
----

# Wyloguj się
Po kliknięciu przycisku „Wyloguj się” użytkownik wyloguje się z systemu.

----

# Zabezpieczenie dwuskładnikowe (2FA)
Uwierzytelnianie dwuskładnikowe chroni główne konto administratora drugim krokiem po podaniu hasła. Otwórz **Ustawienia → Zabezpieczenie dwuskładnikowe → Konfiguruj** i wybierz dokładnie jedną metodę: **Aplikacja uwierzytelniająca (TOTP)**, **Kod wysłany e-mailem** albo **Wyłączone**. Obie metody nie mogą działać jednocześnie.

Dla TOTP uruchom raz `python setup.py install`, jeśli brakuje obsługi QR. Zeskanuj kod QR w Google Authenticator, Microsoft Authenticator, 2FAS, Aegis lub innej aplikacji TOTP, a następnie wpisz aktualny sześciocyfrowy kod. OSPy aktywuje sekret dopiero po tym potwierdzeniu. TOTP wymaga prawidłowego czasu systemowego.

Weryfikacja e-mail jest dostępna tylko wtedy, gdy **E-mail Notifications SSL** jest zainstalowany, uruchomiony oraz ma skonfigurowany serwer SMTP, konto, hasło i odbiorcę. Podczas włączania OSPy natychmiast wysyła kod potwierdzający. Kody logowania są ważne pięć minut i nigdy nie trafiają do kolejki ponownych wysyłek wtyczki.

Po włączeniu zapisz bezpiecznie wyświetlone jednorazowe kody zapasowe. Każdy może raz zastąpić drugi składnik, po czym zostaje usunięty; kody nie są ponownie wyświetlane. Zmiana lub wyłączenie 2FA unieważnia wszystkie zapamiętane logowania przeglądarek. W przypadku utraty telefonu lub braku e-maila użyj kodu zapasowego; bez niego trzeba przywrócić kopię konfiguracji albo lokalnie zresetować 2FA na urządzeniu OSPy.
* [MCP Server](MCP_Server.md) — Uwierzytelniony dostęp MCP dla Codex i zgodnych klientów AI: diagnostyka, sterowanie nawadnianiem z ograniczeniem czasu oraz konfiguracja według osobnych uprawnień klientów. Wtyczka udostępnia zarządzanie klientami i tokenami, bieżący wynik instalacji zależności oraz jawną rejestrację narzędzi innych wtyczek.

----

# Wtyczka Automation Rules
Opcjonalna wtyczka **Automation Rules** tworzy graficzne reguły AND/OR z buforowanych wartości wtyczek monitorujących, włączonych czujników OSPy Pihrt lub Shelly, lokalnej daty i czasu oraz stanów systemu OSPy przeznaczonych tylko do odczytu. Reguła może czekać na trwałe spełnienie warunków, powtarzać alarm i zgłaszać powrót do normy przez Home, przeglądarkę, e-mail, Telegram lub mobilne push. Oddzielny, domyślnie wyłączony przełącznik sterowania umożliwia chronione działania: zatrzymanie wybranych stacji, wszystkich wyjść lub działających programów, wyłączenie harmonogramu, jednorazowe albo ograniczone czasowo cykliczne włączanie konkretnego wyjścia w trybie ręcznym, zmianę globalnego poziomu wody albo wywołanie działania jawnie zadeklarowanego przez innego dostawcę. Historia działań zapisuje każdy start cyklu, pauzę, ponowne uruchomienie, błąd i końcowe zatrzymanie wraz z jego przyczyną. Water Meter 1.2.1 udostępnia pierwsze konkretne działanie dostawcy do jawnego zerowania zgromadzonych liczników. Tryb testowy jedynie symuluje działania i zapisuje wyniki. Opcjonalna blokada incydentu wymaga potwierdzenia administratora po udostępnieniu i dezaktywacji wszystkich warunków; odblokowanie nigdy nie cofa wykonanego działania.

Zgodni uruchomieni dostawcy dodają własne chronione działania. Venetian Blind może otwierać, zatrzymywać, zamykać lub wybierać nachylenie 1–4; Water Tank Monitor może zatrzymać regulację i wyzerować zapisane minimum i maksimum; Current Loop Tanks Monitor może zatrzymać regulację jednego albo wszystkich zbiorników; OSPy Backup może utworzyć archiwum danych wtyczek.

# Wtyczka Irrigation Safety
Opcjonalna wtyczka **Irrigation Safety** łączy rzeczywisty stan stacji i wyjść głównych OSPy z buforowanymi wartościami Water Meter, Pressure Monitor oraz monitorów zbiorników. Dla każdej stacji można ustawić oczekiwany minimalny i maksymalny przepływ, opóźnienie rozruchu oraz czas potwierdzenia usterki. Automatyczne uczenie przyjmuje próbki dopiero po opóźnieniu rozruchu i tylko podczas samodzielnej pracy jednej stacji, a następnie zapisuje odporny zakres rozszerzony o ustawiany margines bezpieczeństwa. Zakresy w pełni skonfigurowanych stacji pracujących równocześnie są sumowane. Wtyczka wykrywa także przepływ bez nawadniania, niedostępny przepływ, brak ciśnienia oraz niski lub niedostępny poziom zbiornika.

Podczas uruchamiania należy użyć trybu **Tylko monitorowanie**. **Aktywna ochrona** może zatrzymać wszystkie wyjścia, wyłączyć oddzielny przekaźnik główny, wyłączyć harmonogram i utrzymać blokadę incydentu do czasu potwierdzenia przez administratora po ustąpieniu usterki. Ograniczone czasowo obejście wyłącza działania sterujące, lecz zachowuje monitoring i powiadomienia. Działanie bezpieczeństwa jest wykonywane przed asynchroniczną wysyłką e-mail lub mobilnego push. Strona odświeża dane, aktywne stacje, postęp uczenia, incydenty i historię w tle.


## Wizard

Przycisk Wizard dla administratora otwiera kolejne kroki konfiguracji i pokazuje istniejące ustawienia. [Wizard](Setup_Wizard.md).
