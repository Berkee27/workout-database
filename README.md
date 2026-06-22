# Workout Database

Python ve SQLite kullanılarak geliştirilmiş basit bir antrenman veritabanı projesidir.

Bu projede egzersiz ekleme, antrenman kaydı oluşturma, kayıtları listeleme, güncelleme, silme ve toplam antrenman hacmi raporu oluşturma işlemleri yapılır.

## Projenin Amacı

Bu projenin amacı, Python ile temel veritabanı mantığını öğrenmektir.

Projede şu konular uygulanmıştır:

* SQLite veritabanı kullanımı
* SQL sorguları
* Tablo oluşturma
* Veri ekleme
* Veri okuma
* Veri güncelleme
* Veri silme
* Foreign key ilişkisi
* JOIN sorgusu
* GROUP BY ile raporlama
* CRUD işlemleri

## Kullanılan Teknolojiler

* Python
* SQLite
* sqlite3 modülü

Ekstra kütüphane gerekmez. `sqlite3`, Python ile birlikte hazır gelir.

## Proje Yapısı

```text
workout-database/
│
├── database.py
├── main.py
└── README.md
```

## Veritabanı Tabloları

Projede iki tablo vardır.

### exercises

Egzersiz bilgilerini tutar.

| Sütun        | Açıklama                     |
| ------------ | ---------------------------- |
| id           | Egzersizin benzersiz kimliği |
| name         | Egzersiz adı                 |
| muscle_group | Çalışan kas grubu            |

### workout_logs

Antrenman kayıtlarını tutar.

| Sütun        | Açıklama                             |
| ------------ | ------------------------------------ |
| id           | Antrenman kaydının benzersiz kimliği |
| exercise_id  | Egzersiz tablosuna bağlı foreign key |
| workout_date | Antrenman tarihi                     |
| weight       | Kullanılan ağırlık                   |
| reps         | Tekrar sayısı                        |
| sets         | Set sayısı                           |

## Kurulum

Projeyi bilgisayara indir:

```bash
git clone https://github.com/KULLANICI_ADIN/workout-database.git
```

Proje klasörüne gir:

```bash
cd workout-database
```

Sanal ortam oluştur:

```bash
python -m venv .venv
```

Windows için sanal ortamı aktif et:

```bash
.venv\Scripts\activate
```

Programı çalıştır:

```bash
python main.py
```

## Beklenen Çıktı

Program çalışınca önce egzersizleri ekler, ardından antrenman kayıtlarını oluşturur.

Daha sonra:

* Bench Press kaydını günceller
* Squat kaydını siler
* Kalan kayıtlar için volume raporu oluşturur

Örnek çıktı:

```text
EXERCISES
--------------------------------------------------
1. Bench Press | Muscle Group: Chest
2. Lat Pulldown | Muscle Group: Back
3. Squat | Muscle Group: Legs

WORKOUT LOGS
--------------------------------------------------------------------------------
Log ID: 1 | Bench Press (Chest) | Date: 2026-06-20 | 60.0 kg x 8 reps x 3 sets | Volume: 1440.0
Log ID: 2 | Lat Pulldown (Back) | Date: 2026-06-20 | 55.0 kg x 10 reps x 3 sets | Volume: 1650.0
Log ID: 3 | Squat (Legs) | Date: 2026-06-20 | 80.0 kg x 6 reps x 4 sets | Volume: 1920.0

VOLUME REPORT
------------------------------------------------------------
Lat Pulldown (Back) | Total Volume: 1650.0
Bench Press (Chest) | Total Volume: 1560.0
```

## Volume Hesabı

Antrenman hacmi şu formülle hesaplanır:

```text
volume = weight * reps * sets
```

Örnek:

```text
Bench Press = 65 kg * 8 tekrar * 3 set = 1560
```

## Öğrenilen Konular

Bu proje ile temel backend ve veri saklama mantığı öğrenilmiştir.

Özellikle şu kavramlar pratik edilmiştir:

* Database
* Table
* Row
* Column
* Primary Key
* Foreign Key
* SQL
* SELECT
* INSERT
* UPDATE
* DELETE
* JOIN
* GROUP BY
* CRUD
* Commit

## Not

Bu proje makine öğrenmesi modeli içermez. Ancak AI projelerinde veriyi saklama, düzenleme ve sorgulama mantığı için temel altyapı sağlar.

İleride bu veriler kullanılarak kişinin güç artışı analiz edilebilir veya sonraki antrenman ağırlığı tahmin edilebilir.
