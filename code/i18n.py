import os

KEYS = (
    "title processes performance app_history startup users details services "
    "name status cpu memory disk network end_task run_task search apps background "
    "utilization speed uptime threads cores in_use available cached read write sent received "
    "enabled disabled enable disable running stopped start stop restart user command "
    "description cpu_time since end_tree language need_root"
).split()

_D = {
 "en": ("English", [
  "Task Manager", "Processes", "Performance", "App history", "Startup apps", "Users", "Details", "Services",
  "Name", "Status", "CPU", "Memory", "Disk", "Network", "End task", "Run new task", "Type a name to search",
  "Apps", "Background processes", "Utilization", "Speed", "Up time", "Threads", "Cores", "In use", "Available",
  "Cached", "Read", "Write", "Sent", "Received", "Enabled", "Disabled", "Enable", "Disable", "Running",
  "Stopped", "Start", "Stop", "Restart", "User", "Command", "Description", "CPU time", "Usage since",
  "End process tree", "Language", "Administrator rights required"]),
 "ru": ("Русский", [
  "Диспетчер задач", "Процессы", "Производительность", "Журнал приложений", "Автозагрузка", "Пользователи", "Подробности", "Службы",
  "Имя", "Состояние", "ЦП", "Память", "Диск", "Сеть", "Снять задачу", "Запустить новую задачу", "Введите имя для поиска",
  "Приложения", "Фоновые процессы", "Загрузка", "Скорость", "Время работы", "Потоки", "Ядра", "Используется", "Доступно",
  "Кэшировано", "Чтение", "Запись", "Отправлено", "Получено", "Включено", "Отключено", "Включить", "Отключить", "Выполняется",
  "Остановлена", "Запустить", "Остановить", "Перезапустить", "Пользователь", "Командная строка", "Описание", "Время ЦП", "Использование с",
  "Завершить дерево процессов", "Язык", "Требуются права администратора"]),
 "uk": ("Українська", [
  "Диспетчер завдань", "Процеси", "Продуктивність", "Журнал програм", "Автозавантаження", "Користувачі", "Подробиці", "Служби",
  "Ім’я", "Стан", "ЦП", "Пам’ять", "Диск", "Мережа", "Зняти завдання", "Запустити нове завдання", "Введіть ім’я для пошуку",
  "Програми", "Фонові процеси", "Завантаження", "Швидкість", "Час роботи", "Потоки", "Ядра", "Використовується", "Доступно",
  "Кешовано", "Читання", "Запис", "Надіслано", "Отримано", "Увімкнено", "Вимкнено", "Увімкнути", "Вимкнути", "Виконується",
  "Зупинено", "Запустити", "Зупинити", "Перезапустити", "Користувач", "Командний рядок", "Опис", "Час ЦП", "Використання з",
  "Завершити дерево процесів", "Мова", "Потрібні права адміністратора"]),
 "bg": ("Български", [
  "Диспечер на задачите", "Процеси", "Производителност", "Хронология на приложенията", "Стартиращи приложения", "Потребители", "Подробности", "Услуги",
  "Име", "Състояние", "ЦП", "Памет", "Диск", "Мрежа", "Прекратяване на задачата", "Изпълнение на нова задача", "Въведете име за търсене",
  "Приложения", "Фонови процеси", "Натоварване", "Скорост", "Време на работа", "Нишки", "Ядра", "В употреба", "Налична",
  "Кеширана", "Четене", "Запис", "Изпратени", "Получени", "Включено", "Изключено", "Включване", "Изключване", "Работи",
  "Спряна", "Стартиране", "Спиране", "Рестартиране", "Потребител", "Команден ред", "Описание", "Време на ЦП", "Използване от",
  "Прекратяване на дървото на процесите", "Език", "Необходими са администраторски права"]),
 "sr": ("Српски (ћирилица)", [
  "Управљач задацима", "Процеси", "Перформансе", "Историја апликација", "Покретање", "Корисници", "Детаљи", "Услуге",
  "Име", "Статус", "ЦПУ", "Меморија", "Диск", "Мрежа", "Заврши задатак", "Покрени нови задатак", "Унесите име за претрагу",
  "Апликације", "Позадински процеси", "Искоришћеност", "Брзина", "Време рада", "Нити", "Језгра", "У употреби", "Доступно",
  "Кеширано", "Читање", "Писање", "Послато", "Примљено", "Омогућено", "Онемогућено", "Омогући", "Онемогући", "Покренуто",
  "Заустављено", "Покрени", "Заустави", "Поново покрени", "Корисник", "Командна линија", "Опис", "Време ЦПУ-а", "Коришћење од",
  "Заврши стабло процеса", "Језик", "Потребна су администраторска права"]),
 "sr-lat": ("Srpski (latinica)", [
  "Upravljač zadacima", "Procesi", "Performanse", "Istorija aplikacija", "Pokretanje", "Korisnici", "Detalji", "Usluge",
  "Ime", "Status", "CPU", "Memorija", "Disk", "Mreža", "Završi zadatak", "Pokreni novi zadatak", "Unesite ime za pretragu",
  "Aplikacije", "Pozadinski procesi", "Iskorišćenost", "Brzina", "Vreme rada", "Niti", "Jezgra", "U upotrebi", "Dostupno",
  "Keširano", "Čitanje", "Pisanje", "Poslato", "Primljeno", "Omogućeno", "Onemogućeno", "Omogući", "Onemogući", "Pokrenuto",
  "Zaustavljeno", "Pokreni", "Zaustavi", "Ponovo pokreni", "Korisnik", "Komandna linija", "Opis", "Vreme CPU-a", "Korišćenje od",
  "Završi stablo procesa", "Jezik", "Potrebna su administratorska prava"]),
 "de": ("Deutsch", [
  "Task-Manager", "Prozesse", "Leistung", "App-Verlauf", "Autostart", "Benutzer", "Details", "Dienste",
  "Name", "Status", "CPU", "Arbeitsspeicher", "Datenträger", "Netzwerk", "Task beenden", "Neuen Task ausführen", "Namen zum Suchen eingeben",
  "Apps", "Hintergrundprozesse", "Auslastung", "Geschwindigkeit", "Betriebszeit", "Threads", "Kerne", "In Verwendung", "Verfügbar",
  "Zwischengespeichert", "Lesen", "Schreiben", "Gesendet", "Empfangen", "Aktiviert", "Deaktiviert", "Aktivieren", "Deaktivieren", "Wird ausgeführt",
  "Beendet", "Starten", "Beenden", "Neu starten", "Benutzer", "Befehlszeile", "Beschreibung", "CPU-Zeit", "Nutzung seit",
  "Prozessstruktur beenden", "Sprache", "Administratorrechte erforderlich"]),
 "fr": ("Français", [
  "Gestionnaire des tâches", "Processus", "Performances", "Historique des applications", "Démarrage", "Utilisateurs", "Détails", "Services",
  "Nom", "État", "Processeur", "Mémoire", "Disque", "Réseau", "Fin de tâche", "Exécuter une nouvelle tâche", "Tapez un nom pour rechercher",
  "Applications", "Processus en arrière-plan", "Utilisation", "Vitesse", "Durée de fonctionnement", "Threads", "Cœurs", "Utilisée", "Disponible",
  "En cache", "Lecture", "Écriture", "Envoyé", "Reçu", "Activé", "Désactivé", "Activer", "Désactiver", "En cours d’exécution",
  "Arrêté", "Démarrer", "Arrêter", "Redémarrer", "Utilisateur", "Ligne de commande", "Description", "Temps processeur", "Utilisation depuis",
  "Fin de l’arborescence des processus", "Langue", "Droits d’administrateur requis"]),
 "es": ("Español", [
  "Administrador de tareas", "Procesos", "Rendimiento", "Historial de aplicaciones", "Aplicaciones de arranque", "Usuarios", "Detalles", "Servicios",
  "Nombre", "Estado", "CPU", "Memoria", "Disco", "Red", "Finalizar tarea", "Ejecutar nueva tarea", "Escriba un nombre para buscar",
  "Aplicaciones", "Procesos en segundo plano", "Utilización", "Velocidad", "Tiempo activo", "Subprocesos", "Núcleos", "En uso", "Disponible",
  "En caché", "Lectura", "Escritura", "Enviado", "Recibido", "Habilitado", "Deshabilitado", "Habilitar", "Deshabilitar", "En ejecución",
  "Detenido", "Iniciar", "Detener", "Reiniciar", "Usuario", "Línea de comandos", "Descripción", "Tiempo de CPU", "Uso desde",
  "Finalizar árbol de procesos", "Idioma", "Se requieren permisos de administrador"]),
 "it": ("Italiano", [
  "Gestione attività", "Processi", "Prestazioni", "Cronologia app", "App di avvio", "Utenti", "Dettagli", "Servizi",
  "Nome", "Stato", "CPU", "Memoria", "Disco", "Rete", "Termina attività", "Esegui nuova attività", "Digita un nome per cercare",
  "App", "Processi in background", "Utilizzo", "Velocità", "Tempo di attività", "Thread", "Core", "In uso", "Disponibile",
  "Memorizzato nella cache", "Lettura", "Scrittura", "Inviati", "Ricevuti", "Abilitato", "Disabilitato", "Abilita", "Disabilita", "In esecuzione",
  "Arrestato", "Avvia", "Arresta", "Riavvia", "Utente", "Riga di comando", "Descrizione", "Tempo CPU", "Utilizzo dal",
  "Termina albero dei processi", "Lingua", "Sono necessari i privilegi di amministratore"]),
 "pt": ("Português", [
  "Gestor de Tarefas", "Processos", "Desempenho", "Histórico de aplicações", "Aplicações de arranque", "Utilizadores", "Detalhes", "Serviços",
  "Nome", "Estado", "CPU", "Memória", "Disco", "Rede", "Terminar tarefa", "Executar nova tarefa", "Escreva um nome para pesquisar",
  "Aplicações", "Processos em segundo plano", "Utilização", "Velocidade", "Tempo de atividade", "Threads", "Núcleos", "Em utilização", "Disponível",
  "Em cache", "Leitura", "Escrita", "Enviado", "Recebido", "Ativado", "Desativado", "Ativar", "Desativar", "Em execução",
  "Parado", "Iniciar", "Parar", "Reiniciar", "Utilizador", "Linha de comandos", "Descrição", "Tempo de CPU", "Utilização desde",
  "Terminar árvore de processos", "Idioma", "São necessárias permissões de administrador"]),
 "pt-BR": ("Português (Brasil)", [
  "Gerenciador de Tarefas", "Processos", "Desempenho", "Histórico de aplicativos", "Aplicativos de inicialização", "Usuários", "Detalhes", "Serviços",
  "Nome", "Status", "CPU", "Memória", "Disco", "Rede", "Finalizar tarefa", "Executar nova tarefa", "Digite um nome para pesquisar",
  "Aplicativos", "Processos em segundo plano", "Utilização", "Velocidade", "Tempo de atividade", "Threads", "Núcleos", "Em uso", "Disponível",
  "Em cache", "Leitura", "Gravação", "Enviado", "Recebido", "Habilitado", "Desabilitado", "Habilitar", "Desabilitar", "Em execução",
  "Parado", "Iniciar", "Parar", "Reiniciar", "Usuário", "Linha de comando", "Descrição", "Tempo de CPU", "Uso desde",
  "Finalizar árvore de processos", "Idioma", "Direitos de administrador necessários"]),
 "nl": ("Nederlands", [
  "Taakbeheer", "Processen", "Prestaties", "App-geschiedenis", "Opstart-apps", "Gebruikers", "Details", "Services",
  "Naam", "Status", "CPU", "Geheugen", "Schijf", "Netwerk", "Taak beëindigen", "Nieuwe taak uitvoeren", "Typ een naam om te zoeken",
  "Apps", "Achtergrondprocessen", "Gebruik", "Snelheid", "Uptime", "Threads", "Kernen", "In gebruik", "Beschikbaar",
  "In cache", "Lezen", "Schrijven", "Verzonden", "Ontvangen", "Ingeschakeld", "Uitgeschakeld", "Inschakelen", "Uitschakelen", "Actief",
  "Gestopt", "Starten", "Stoppen", "Opnieuw starten", "Gebruiker", "Opdrachtregel", "Beschrijving", "CPU-tijd", "Gebruik sinds",
  "Processtructuur beëindigen", "Taal", "Beheerdersrechten vereist"]),
 "pl": ("Polski", [
  "Menedżer zadań", "Procesy", "Wydajność", "Historia aplikacji", "Aplikacje uruchamiane przy starcie", "Użytkownicy", "Szczegóły", "Usługi",
  "Nazwa", "Stan", "Procesor", "Pamięć", "Dysk", "Sieć", "Zakończ zadanie", "Uruchom nowe zadanie", "Wpisz nazwę, aby wyszukać",
  "Aplikacje", "Procesy w tle", "Wykorzystanie", "Szybkość", "Czas pracy", "Wątki", "Rdzenie", "W użyciu", "Dostępna",
  "W pamięci podręcznej", "Odczyt", "Zapis", "Wysłano", "Odebrano", "Włączone", "Wyłączone", "Włącz", "Wyłącz", "Uruchomiona",
  "Zatrzymana", "Uruchom", "Zatrzymaj", "Uruchom ponownie", "Użytkownik", "Wiersz polecenia", "Opis", "Czas procesora", "Użycie od",
  "Zakończ drzewo procesów", "Język", "Wymagane uprawnienia administratora"]),
 "cs": ("Čeština", [
  "Správce úloh", "Procesy", "Výkon", "Historie aplikací", "Aplikace po spuštění", "Uživatelé", "Podrobnosti", "Služby",
  "Název", "Stav", "Procesor", "Paměť", "Disk", "Síť", "Ukončit úlohu", "Spustit novou úlohu", "Zadejte název pro hledání",
  "Aplikace", "Procesy na pozadí", "Využití", "Rychlost", "Doba provozu", "Vlákna", "Jádra", "Používáno", "Dostupné",
  "V mezipaměti", "Čtení", "Zápis", "Odesláno", "Přijato", "Povoleno", "Zakázáno", "Povolit", "Zakázat", "Spuštěno",
  "Zastaveno", "Spustit", "Zastavit", "Restartovat", "Uživatel", "Příkazový řádek", "Popis", "Čas procesoru", "Využití od",
  "Ukončit strom procesů", "Jazyk", "Vyžadována oprávnění správce"]),
 "sv": ("Svenska", [
  "Aktivitetshanteraren", "Processer", "Prestanda", "Apphistorik", "Appar vid start", "Användare", "Information", "Tjänster",
  "Namn", "Status", "CPU", "Minne", "Disk", "Nätverk", "Avsluta aktivitet", "Kör ny aktivitet", "Skriv ett namn för att söka",
  "Appar", "Bakgrundsprocesser", "Användning", "Hastighet", "Drifttid", "Trådar", "Kärnor", "Används", "Tillgängligt",
  "Cachat", "Läsning", "Skrivning", "Skickat", "Mottaget", "Aktiverad", "Inaktiverad", "Aktivera", "Inaktivera", "Körs",
  "Stoppad", "Starta", "Stoppa", "Starta om", "Användare", "Kommandorad", "Beskrivning", "CPU-tid", "Användning sedan",
  "Avsluta processträd", "Språk", "Administratörsbehörighet krävs"]),
 "da": ("Dansk", [
  "Jobliste", "Processer", "Ydelse", "Apphistorik", "Apps ved start", "Brugere", "Detaljer", "Tjenester",
  "Navn", "Status", "CPU", "Hukommelse", "Disk", "Netværk", "Afslut job", "Kør nyt job", "Skriv et navn for at søge",
  "Apps", "Baggrundsprocesser", "Udnyttelse", "Hastighed", "Oppetid", "Tråde", "Kerner", "I brug", "Tilgængelig",
  "Cachelagret", "Læsning", "Skrivning", "Sendt", "Modtaget", "Aktiveret", "Deaktiveret", "Aktivér", "Deaktivér", "Kører",
  "Stoppet", "Start", "Stop", "Genstart", "Bruger", "Kommandolinje", "Beskrivelse", "CPU-tid", "Brug siden",
  "Afslut procestræ", "Sprog", "Administratorrettigheder påkrævet"]),
 "fi": ("Suomi", [
  "Tehtävienhallinta", "Prosessit", "Suorituskyky", "Sovellushistoria", "Käynnistyssovellukset", "Käyttäjät", "Tiedot", "Palvelut",
  "Nimi", "Tila", "Suoritin", "Muisti", "Levy", "Verkko", "Lopeta tehtävä", "Suorita uusi tehtävä", "Kirjoita hakusana",
  "Sovellukset", "Taustaprosessit", "Käyttö", "Nopeus", "Käyttöaika", "Säikeet", "Ytimet", "Käytössä", "Käytettävissä",
  "Välimuistissa", "Luku", "Kirjoitus", "Lähetetty", "Vastaanotettu", "Käytössä", "Ei käytössä", "Ota käyttöön", "Poista käytöstä", "Käynnissä",
  "Pysäytetty", "Käynnistä", "Pysäytä", "Käynnistä uudelleen", "Käyttäjä", "Komentorivi", "Kuvaus", "Suoritinaika", "Käyttö alkaen",
  "Lopeta prosessipuu", "Kieli", "Vaatii järjestelmänvalvojan oikeudet"]),
 "hu": ("Magyar", [
  "Feladatkezelő", "Folyamatok", "Teljesítmény", "Alkalmazáselőzmények", "Indítópult", "Felhasználók", "Részletek", "Szolgáltatások",
  "Név", "Állapot", "Processzor", "Memória", "Lemez", "Hálózat", "Feladat befejezése", "Új feladat futtatása", "Írjon be egy nevet a kereséshez",
  "Alkalmazások", "Háttérfolyamatok", "Kihasználtság", "Sebesség", "Üzemidő", "Szálak", "Magok", "Használatban", "Elérhető",
  "Gyorsítótárazott", "Olvasás", "Írás", "Elküldve", "Fogadva", "Engedélyezve", "Letiltva", "Engedélyezés", "Letiltás", "Fut",
  "Leállítva", "Indítás", "Leállítás", "Újraindítás", "Felhasználó", "Parancssor", "Leírás", "Processzoridő", "Használat ettől",
  "Folyamatfa befejezése", "Nyelv", "Rendszergazdai jogosultság szükséges"]),
 "tr": ("Türkçe", [
  "Görev Yöneticisi", "İşlemler", "Performans", "Uygulama geçmişi", "Başlangıç uygulamaları", "Kullanıcılar", "Ayrıntılar", "Hizmetler",
  "Ad", "Durum", "CPU", "Bellek", "Disk", "Ağ", "Görevi sonlandır", "Yeni görev çalıştır", "Aramak için bir ad yazın",
  "Uygulamalar", "Arka plan işlemleri", "Kullanım", "Hız", "Çalışma süresi", "İş parçacıkları", "Çekirdekler", "Kullanımda", "Kullanılabilir",
  "Önbellekte", "Okuma", "Yazma", "Gönderilen", "Alınan", "Etkin", "Devre dışı", "Etkinleştir", "Devre dışı bırak", "Çalışıyor",
  "Durduruldu", "Başlat", "Durdur", "Yeniden başlat", "Kullanıcı", "Komut satırı", "Açıklama", "CPU süresi", "Kullanım başlangıcı",
  "İşlem ağacını sonlandır", "Dil", "Yönetici hakları gerekli"]),
 "ca": ("Català", [
  "Gestor de tasques", "Processos", "Rendiment", "Historial d’aplicacions", "Aplicacions d’inici", "Usuaris", "Detalls", "Serveis",
  "Nom", "Estat", "CPU", "Memòria", "Disc", "Xarxa", "Finalitza la tasca", "Executa una tasca nova", "Escriviu un nom per cercar",
  "Aplicacions", "Processos en segon pla", "Utilització", "Velocitat", "Temps d’activitat", "Fils", "Nuclis", "En ús", "Disponible",
  "A la memòria cau", "Lectura", "Escriptura", "Enviat", "Rebut", "Activat", "Desactivat", "Activa", "Desactiva", "En execució",
  "Aturat", "Inicia", "Atura", "Reinicia", "Usuari", "Línia d’ordres", "Descripció", "Temps de CPU", "Ús des de",
  "Finalitza l’arbre de processos", "Idioma", "Calen permisos d’administrador"]),
 "ja": ("日本語", [
  "タスク マネージャー", "プロセス", "パフォーマンス", "アプリの履歴", "スタートアップ アプリ", "ユーザー", "詳細", "サービス",
  "名前", "状態", "CPU", "メモリ", "ディスク", "ネットワーク", "タスクの終了", "新しいタスクの実行", "検索する名前を入力",
  "アプリ", "バックグラウンド プロセス", "使用率", "速度", "稼働時間", "スレッド", "コア", "使用中", "利用可能",
  "キャッシュ済み", "読み取り", "書き込み", "送信", "受信", "有効", "無効", "有効にする", "無効にする", "実行中",
  "停止中", "開始", "停止", "再起動", "ユーザー", "コマンド ライン", "説明", "CPU 時間", "使用状況の開始日",
  "プロセス ツリーの終了", "言語", "管理者権限が必要です"]),
 "ko": ("한국어", [
  "작업 관리자", "프로세스", "성능", "앱 기록", "시작프로그램", "사용자", "세부 정보", "서비스",
  "이름", "상태", "CPU", "메모리", "디스크", "네트워크", "작업 끝내기", "새 작업 실행", "검색할 이름 입력",
  "앱", "백그라운드 프로세스", "사용률", "속도", "가동 시간", "스레드", "코어", "사용 중", "사용 가능",
  "캐시됨", "읽기", "쓰기", "보냄", "받음", "사용", "사용 안 함", "사용으로 설정", "사용 안 함으로 설정", "실행 중",
  "중지됨", "시작", "중지", "다시 시작", "사용자", "명령줄", "설명", "CPU 시간", "사용 시작일",
  "프로세스 트리 끝내기", "언어", "관리자 권한이 필요합니다"]),
 "zh-CN": ("简体中文", [
  "任务管理器", "进程", "性能", "应用历史记录", "启动应用", "用户", "详细信息", "服务",
  "名称", "状态", "CPU", "内存", "磁盘", "网络", "结束任务", "运行新任务", "键入名称以搜索",
  "应用", "后台进程", "利用率", "速度", "正常运行时间", "线程", "内核", "使用中", "可用",
  "已缓存", "读取", "写入", "已发送", "已接收", "已启用", "已禁用", "启用", "禁用", "正在运行",
  "已停止", "启动", "停止", "重启", "用户", "命令行", "描述", "CPU 时间", "使用情况起始于",
  "结束进程树", "语言", "需要管理员权限"]),
 "zh-TW": ("繁體中文", [
  "工作管理員", "處理程序", "效能", "應用程式歷程記錄", "開機應用程式", "使用者", "詳細資料", "服務",
  "名稱", "狀態", "CPU", "記憶體", "磁碟", "網路", "結束工作", "執行新工作", "輸入名稱以搜尋",
  "應用程式", "背景處理程序", "使用率", "速度", "運作時間", "執行緒", "核心", "使用中", "可用",
  "已快取", "讀取", "寫入", "已傳送", "已接收", "已啟用", "已停用", "啟用", "停用", "執行中",
  "已停止", "啟動", "停止", "重新啟動", "使用者", "命令列", "描述", "CPU 時間", "使用情況起始於",
  "結束處理程序樹狀結構", "語言", "需要系統管理員權限"]),
}


_BACK = {
    "en": "Back", "ru": "Назад", "uk": "Назад", "bg": "Назад", "sr": "Назад", "sr-lat": "Nazad",
    "de": "Zurück", "fr": "Retour", "es": "Atrás", "it": "Indietro", "pt": "Voltar", "pt-BR": "Voltar",
    "nl": "Terug", "pl": "Wstecz", "cs": "Zpět", "sv": "Tillbaka", "da": "Tilbage", "fi": "Takaisin",
    "hu": "Vissza", "tr": "Geri", "ca": "Enrere", "ja": "戻る", "ko": "뒤로", "zh-CN": "返回", "zh-TW": "返回",
}


XKEYS = "logical_cpus swap total free drives adapters address".split()
_X = {
    "en": ["Logical processors", "Swap", "Total", "Free", "Drives", "Network adapters", "Address"],
    "ru": ["Логические процессоры", "Подкачка", "Всего", "Свободно", "Диски", "Сетевые адаптеры", "Адрес"],
    "uk": ["Логічні процесори", "Підкачка", "Усього", "Вільно", "Диски", "Мережеві адаптери", "Адреса"],
    "bg": ["Логически процесори", "Swap", "Общо", "Свободна", "Дискове", "Мрежови адаптери", "Адрес"],
    "sr": ["Логички процесори", "Swap", "Укупно", "Слободно", "Дискови", "Мрежни адаптери", "Адреса"],
    "sr-lat": ["Logički procesori", "Swap", "Ukupno", "Slobodno", "Diskovi", "Mrežni adapteri", "Adresa"],
    "de": ["Logische Prozessoren", "Auslagerung", "Gesamt", "Frei", "Laufwerke", "Netzwerkadapter", "Adresse"],
    "fr": ["Processeurs logiques", "Swap", "Total", "Libre", "Disques", "Cartes réseau", "Adresse"],
    "es": ["Procesadores lógicos", "Intercambio", "Total", "Libre", "Unidades", "Adaptadores de red", "Dirección"],
    "it": ["Processori logici", "Swap", "Totale", "Libera", "Unità", "Schede di rete", "Indirizzo"],
    "pt": ["Processadores lógicos", "Swap", "Total", "Livre", "Unidades", "Adaptadores de rede", "Endereço"],
    "pt-BR": ["Processadores lógicos", "Swap", "Total", "Livre", "Unidades", "Adaptadores de rede", "Endereço"],
    "nl": ["Logische processors", "Swap", "Totaal", "Vrij", "Schijven", "Netwerkadapters", "Adres"],
    "pl": ["Procesory logiczne", "Swap", "Razem", "Wolne", "Dyski", "Karty sieciowe", "Adres"],
    "cs": ["Logické procesory", "Odkládací prostor", "Celkem", "Volné", "Disky", "Síťové adaptéry", "Adresa"],
    "sv": ["Logiska processorer", "Växling", "Totalt", "Ledigt", "Enheter", "Nätverkskort", "Adress"],
    "da": ["Logiske processorer", "Swap", "I alt", "Ledig", "Drev", "Netværkskort", "Adresse"],
    "fi": ["Loogiset prosessorit", "Swap", "Yhteensä", "Vapaana", "Asemat", "Verkkosovittimet", "Osoite"],
    "hu": ["Logikai processzorok", "Swap", "Összesen", "Szabad", "Meghajtók", "Hálózati adapterek", "Cím"],
    "tr": ["Mantıksal işlemciler", "Takas", "Toplam", "Boş", "Sürücüler", "Ağ bağdaştırıcıları", "Adres"],
    "ca": ["Processadors lògics", "Intercanvi", "Total", "Lliure", "Unitats", "Adaptadors de xarxa", "Adreça"],
    "ja": ["論理プロセッサ", "スワップ", "合計", "空き", "ドライブ", "ネットワーク アダプター", "アドレス"],
    "ko": ["논리 프로세서", "스왑", "전체", "사용 가능", "드라이브", "네트워크 어댑터", "주소"],
    "zh-CN": ["逻辑处理器", "交换", "总计", "空闲", "驱动器", "网络适配器", "地址"],
    "zh-TW": ["邏輯處理器", "交換", "總計", "可用", "磁碟機", "網路介面卡", "位址"],
}


NKEYS = (
    "settings appearance theme theme_system theme_light theme_dark accent "
    "acc_blue acc_purple acc_green acc_orange acc_red acc_teal "
    "version website about updates check_updates update_now checking up_to_date update_available "
    "updating update_done update_failed restart_app "
    "system_info operating_system kernel hostname architecture boot_time desktop session "
    "hardware software cpu_model ram gpu board bios storage python gtk app unknown"
).split()
_N = {
    "en": ["Settings", "Appearance", "Theme", "System", "Light", "Dark", "Accent color",
           "Blue", "Purple", "Green", "Orange", "Red", "Teal",
           "Version", "Website", "About", "Updates", "Check for updates", "Update now", "Checking…", "You have the latest version",
           "New version available", "Updating…", "Updated. Restart the app to apply.", "Update failed", "Restart",
           "System", "Operating system", "Kernel", "Host name", "Architecture", "Boot time", "Desktop", "Session",
           "Hardware", "Software", "Processor", "Installed memory", "Graphics", "Motherboard", "BIOS / UEFI", "Storage",
           "Python", "GTK", "Application", "Unknown"],
    "ru": ["Настройки", "Оформление", "Тема", "Системная", "Светлая", "Тёмная", "Цвет акцента",
           "Синий", "Фиолетовый", "Зелёный", "Оранжевый", "Красный", "Бирюзовый",
           "Версия", "Сайт", "О программе", "Обновления", "Проверить обновления", "Обновить", "Проверка…", "Установлена последняя версия",
           "Доступна новая версия", "Обновление…", "Обновлено. Перезапустите приложение.", "Не удалось обновить", "Перезапустить",
           "Система", "Операционная система", "Ядро", "Имя компьютера", "Архитектура", "Время загрузки", "Окружение рабочего стола", "Сеанс",
           "Оборудование", "Программное обеспечение", "Процессор", "Установленная память", "Видеокарта", "Материнская плата", "BIOS / UEFI", "Накопители",
           "Python", "GTK", "Приложение", "Неизвестно"],
    "uk": ["Налаштування", "Оформлення", "Тема", "Системна", "Світла", "Темна", "Колір акценту",
           "Синій", "Фіолетовий", "Зелений", "Помаранчевий", "Червоний", "Бірюзовий",
           "Версія", "Сайт", "Про програму", "Оновлення", "Перевірити оновлення", "Оновити", "Перевірка…", "Встановлено останню версію",
           "Доступна нова версія", "Оновлення…", "Оновлено. Перезапустіть програму.", "Не вдалося оновити", "Перезапустити",
           "Система", "Операційна система", "Ядро", "Ім’я комп’ютера", "Архітектура", "Час завантаження", "Робоче середовище", "Сеанс",
           "Обладнання", "Програмне забезпечення", "Процесор", "Встановлена пам’ять", "Відеокарта", "Материнська плата", "BIOS / UEFI", "Накопичувачі",
           "Python", "GTK", "Програма", "Невідомо"],
    "de": ["Einstellungen", "Darstellung", "Design", "System", "Hell", "Dunkel", "Akzentfarbe",
           "Blau", "Violett", "Grün", "Orange", "Rot", "Türkis",
           "Version", "Website", "Info", "Updates", "Nach Updates suchen", "Jetzt aktualisieren", "Wird geprüft…", "Neueste Version installiert",
           "Neue Version verfügbar", "Wird aktualisiert…", "Aktualisiert. App neu starten.", "Update fehlgeschlagen", "Neu starten",
           "System", "Betriebssystem", "Kernel", "Hostname", "Architektur", "Startzeit", "Desktop", "Sitzung",
           "Hardware", "Software", "Prozessor", "Installierter Speicher", "Grafik", "Hauptplatine", "BIOS / UEFI", "Speicher",
           "Python", "GTK", "Anwendung", "Unbekannt"],
    "fr": ["Paramètres", "Apparence", "Thème", "Système", "Clair", "Sombre", "Couleur d’accent",
           "Bleu", "Violet", "Vert", "Orange", "Rouge", "Turquoise",
           "Version", "Site web", "À propos", "Mises à jour", "Rechercher des mises à jour", "Mettre à jour", "Recherche…", "Dernière version installée",
           "Nouvelle version disponible", "Mise à jour…", "Mis à jour. Redémarrez l’application.", "Échec de la mise à jour", "Redémarrer",
           "Système", "Système d’exploitation", "Noyau", "Nom d’hôte", "Architecture", "Heure de démarrage", "Bureau", "Session",
           "Matériel", "Logiciel", "Processeur", "Mémoire installée", "Graphiques", "Carte mère", "BIOS / UEFI", "Stockage",
           "Python", "GTK", "Application", "Inconnu"],
    "es": ["Configuración", "Apariencia", "Tema", "Sistema", "Claro", "Oscuro", "Color de énfasis",
           "Azul", "Morado", "Verde", "Naranja", "Rojo", "Turquesa",
           "Versión", "Sitio web", "Acerca de", "Actualizaciones", "Buscar actualizaciones", "Actualizar ahora", "Comprobando…", "Tiene la última versión",
           "Nueva versión disponible", "Actualizando…", "Actualizado. Reinicie la aplicación.", "Error al actualizar", "Reiniciar",
           "Sistema", "Sistema operativo", "Kernel", "Nombre del equipo", "Arquitectura", "Hora de arranque", "Escritorio", "Sesión",
           "Hardware", "Software", "Procesador", "Memoria instalada", "Gráficos", "Placa base", "BIOS / UEFI", "Almacenamiento",
           "Python", "GTK", "Aplicación", "Desconocido"],
}
assert all(len(v) == len(NKEYS) for v in _N.values())


_SYS = {
    "en": "System", "ru": "Система", "uk": "Система", "bg": "Система", "sr": "Систем", "sr-lat": "Sistem",
    "de": "System", "fr": "Système", "es": "Sistema", "it": "Sistema", "pt": "Sistema", "pt-BR": "Sistema",
    "nl": "Systeem", "pl": "System", "cs": "Systém", "sv": "System", "da": "System", "fi": "Järjestelmä",
    "hu": "Rendszer", "tr": "Sistem", "ca": "Sistema", "ja": "システム", "ko": "시스템", "zh-CN": "系统", "zh-TW": "系統",
}


CODES = {"sr-lat": "sr-Latn"}


def short(code):
    return CODES.get(code, code)


NAMES = [(code, name) for code, (name, _) in _D.items()]
TR = {}
_en = dict(zip(KEYS, _D["en"][1]))
_en["back"] = _BACK["en"]
_en.update(zip(XKEYS, _X["en"]))
_en.update(zip(NKEYS, _N["en"]))
for _code, (_name, _vals) in _D.items():
    d = dict(_en)
    d.update(zip(KEYS, _vals))
    d.update(zip(XKEYS, _X.get(_code, _X["en"])))
    d.update(zip(NKEYS, _N.get(_code, _N["en"])))
    d["back"] = _BACK.get(_code, _BACK["en"])
    d["system"] = d["system_info"] = _SYS.get(_code, _SYS["en"])
    TR[_code] = d


def detect():
    v = "en"
    for var in ("LC_ALL", "LC_MESSAGES", "LANGUAGE", "LANG"):
        if os.environ.get(var):
            v = os.environ[var]
            break
    v = v.split(":")[0].split(".")[0]
    mod = ""
    if "@" in v:
        v, mod = v.split("@", 1)
    lang, _, terr = v.partition("_")
    lang, terr = lang.lower(), terr.upper()
    if lang == "pt":
        return "pt-BR" if terr == "BR" else "pt"
    if lang == "zh":
        return "zh-TW" if terr in ("TW", "HK", "MO") else "zh-CN"
    if lang == "sr":
        return "sr-lat" if mod == "latin" else "sr"
    return lang if lang in TR else "en"
