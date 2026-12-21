🎓 University Assistant Telegram Bot
Layihə haqqında
University Assistant tələbələrin gündəlik tədris işlərini asanlaşdırmaq üçün hazırlanmış Telegram botudur.
Bot vasitəsilə tələbələr dərs cədvəllərini, tapşırıqlarını və imtahanlarını idarə edə bilirlər. Məlumatlar SQLite verilənlər bazasında saxlanılır.
Layihə Python, Telegram Bot API, SQLite, Docker və Docker Compose texnologiyalarından istifadə etməklə hazırlanıb.

Əsas funksiyalar
📚 Dərs cədvəli
- Yeni dərs əlavə etmək
- Dərsin gününü, fənnini və saatını qeyd etmək
- Dərslərin siyahısına baxmaq
- Dərsi ID vasitəsilə silmək

📋 Tapşırıqlar
- Yeni tapşırıq əlavə etmək
- Tapşırığın son tarixini qeyd etmək
- Bütün tapşırıqlara baxmaq
- Tapşırığı ID vasitəsilə silmək

📝 İmtahanlar
- Yeni imtahan əlavə etmək
- Fənnin adını, imtahanın tarixini və saatını qeyd etmək
- İmtahanların siyahısına baxmaq
- İmtahanı ID vasitəsilə silmək

Digər funksiyalar
- Ana menyu və kömək bölməsi
- Tarix və saat formatının yoxlanılması
- Əməliyyatların ləğv edilməsi
- Hər istifadəçinin məlumatlarının ayrıca saxlanılması

İstifadə olunan texnologiyalar
Texnologiya| Təyinatı
Python| Botun əsas proqramlaşdırma dili
python-telegram-bot| Telegram ilə əlaqənin qurulması
SQLite| Məlumatların saxlanılması
Docker| Tətbiqin konteynerdə işə salınması
Docker Compose| Konteynerlərin idarə olunması
Ubuntu VM| Tətbiqin serverdə işlədilməsi
Git və GitHub| Versiya nəzarəti və komanda işi
python-dotenv| Mühit dəyişənlərinin oxunması

Layihənin strukturu
UniversityAssistant/
├── bot.py
├── database.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

- "bot.py" — botun əsas məntiqi, menyular və istifadəçi əməliyyatları.
- "database.py" — SQLite bazası ilə işləyən funksiyalar.
- "Dockerfile" — Docker image yaratmaq üçün təlimatlar.
- "docker-compose.yml" — konteynerin işə salınması və idarə olunması.
- "requirements.txt" — Python kitabxanalarının siyahısı.
- ".env.example" — mühit dəyişənlərinin nümunəsi.
- ".gitignore" — Git tərəfindən izlənməməli faylların siyahısı.
- "README.md" — layihənin sənədləşdirilməsi.

Sistem arxitekturası

İstifadəçi
    ↕
Telegram
    ↕
Telegram Bot API
    ↕
Ubuntu VM
┌─────────────────────────────┐
│ Docker konteyneri           │
│                             │
│ bot.py                      │
│    ↕                        │
│ database.py                 │
└─────────────┬───────────────┘
              ↕
       SQLite database

İstifadəçi Telegram vasitəsilə bota mesaj göndərir. Bot mesajı emal edir və lazım olduqda SQLite bazasında məlumat əlavə edir, oxuyur və ya silir.
Docker tətbiqin asılılıqları ilə birlikdə konteynerdə işləməsini təmin edir. SQLite faylı Docker volume vasitəsilə saxlanılmalıdır ki, konteyner yenidən yaradıldıqda məlumatlar itirilməsin.

Verilənlər bazası
Layihədə üç əsas cədvəl mövcuddur:
Cədvəl| Sütunlar
tasks| id, user_id, title, deadline
lessons| id, user_id, day, subject, time
exams| id, user_id, subject, date, time
"user_id" vasitəsilə hər istifadəçinin məlumatları digər istifadəçilərin məlumatlarından ayrılır.

Layihənin işə salınması
1. Repozitoriyanı klonlamaq
git clone <REPO_LINK>
cd UniversityAssistant
2. Mühit dəyişənlərini hazırlamaq
Layihənin əsas qovluğunda ".env" faylı yaradın:
BOT_TOKEN=your_telegram_bot_token
Token BotFather vasitəsilə əldə edilir. Real token GitHub reposuna yüklənməməlidir.
3. Docker ilə işə salmaq
docker compose up -d --build
4. Konteynerin vəziyyətini yoxlamaq
docker compose ps
5. Botun loqlarına baxmaq
docker compose logs -f
6. Konteyneri dayandırmaq
docker compose down
Məlumatların saxlanılması
SQLite verilənlər bazası "/app/data/university.db" yolunda saxlanılır.
Docker volume istifadə edildikdə konteyner dayandırılsa və ya yenidən yaradılsa belə, verilənlər bazasındakı məlumatlar qorunur.

Təhlükəsizlik
- Telegram bot tokeni ".env" faylında saxlanılır.
- ".env" faylı GitHub reposuna yüklənmir.
- SQL sorğularında parametrli sorğulardan istifadə edilir.
- İstifadəçilər yalnız öz məlumatlarını görə və silə bilirlər.
- SQLite bazası internetə ayrıca açılmır.

Layihənin test edilməsi
Aşağıdakı ssenarilər yoxlanıla bilər:
- "/start" əmri ilə əsas menyunun açılması
- Tapşırıq əlavə etmək, siyahıya baxmaq və silmək
- Dərs əlavə etmək, siyahıya baxmaq və silmək
- İmtahan əlavə etmək, siyahıya baxmaq və silmək
- Yanlış tarix və saat daxil edildikdə xəbərdarlıq alınması
- Əməliyyatın ləğv edilməsi
- Konteyner yenidən başladıldıqdan sonra məlumatların qorunması

Komanda və iş bölgüsü
Layihə bütün komanda üzvlərinin birgə fəaliyyəti nəticəsində hazırlanmışdır. Komandanın bütün üzvləri layihənin hazırlanmasında, proqramlaşdırılmasında və təkmilləşdirilməsində iştirak ediblər.

Layihənin gələcək inkişafı
- İmtahan və tapşırıq xatırlatmaları
- Dərs cədvəlinin avtomatik sıralanması
- Avtomatik ehtiyat nüsxələmə
- Tapşırıqların redaktə edilməsi
- Elanların idarə olunması

Botun adı
University Assistant
Botdan istifadə etmək üçün Telegram-da botun istifadəçi adını axtarın və "/start" əmrini göndərin.
