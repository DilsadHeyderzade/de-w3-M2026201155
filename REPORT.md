# Week 3 – Python ilə Data Mühəndisliyi

## 1. Domenin təhlili

Layihədə onlayn kurs platformasının qeydiyyat prosesi təhlil edilmişdir. Tələbələr müxtəlif kurslara qeydiyyatdan keçir və hər qeydiyyat əməliyyatı üzrə məlumatlar saxlanılır. Tələbələrin filial və tarif məlumatlarında baş verən dəyişikliklər də izlənilir. Bu məlumatlar əsasında aylıq qeydiyyat sayı və gəlir göstəriciləri hesablanır.

**Fact table grain:** fact_events cədvəlinin hər sətri bir tələbənin müəyyən tarixdə kursa qeydiyyat əməliyyatını əks etdirir.

## 2. Star Schema

Layihədə aşağıdakı cədvəllər yaradılmışdır:

- dim_person – tələbələr haqqında məlumatlar;
- dim_item – kurslar haqqında məlumatlar;
- dim_date – tarix məlumatları;
- fact_events – qeydiyyat əməliyyatları.

Cədvəllərdə Primary Key, Foreign Key, NOT NULL və CHECK məhdudiyyətlərindən istifadə edilmişdir.

## 3. Məlumatların yüklənməsi

CSV fayllarındakı məlumatlar Python, Pandas və SQLAlchemy vasitəsilə DuckDB bazasına yüklənmişdir.

Yüklənmiş məlumatların sayı:

| Cədvəl | Sətir sayı |
|---|---:|
| dim_person | 855 |
| dim_item | 300 |
| dim_date | 332 |
| fact_events | 25000 |

## 4. SCD Type 2

Tələbələrin filial və tarif dəyişikliklərini tarixçədə saxlamaq üçün SCD Type 2 tətbiq edilmişdir.

Ən çox dəyişiklik edən tələbə: person_id = 245.

Bu tələbənin 2 dəyişikliyi və 3 versiyası mövcuddur. Versiyalar valid_from, valid_to və is_current sütunları vasitəsilə izlənilir.

## 5. Analitik sorğular

Aşağıdakı analitik sorğular hazırlanmışdır:

1. Filiallar üzrə aylıq qeydiyyat sayı və gəlir CTE vasitəsilə hesablanmışdır.
2. Hər ay üzrə ən çox qeydiyyat edilən ilk 3 kurs RANK funksiyası ilə müəyyən edilmişdir. RANK bərabər nəticələri eyni sıralamada göstərdiyi üçün seçilmişdir.
3. Filiallar üzrə aylıq gəlir artımı LAG funksiyası ilə hesablanmışdır.
4. Heç istifadə edilməyən kurslar anti-join vasitəsilə axtarılmışdır. Nəticədə istifadə edilməyən kurs tapılmamışdır.
5. SCD Type 2 və SCD Type 1 yanaşmaları üzrə filial gəlirləri müqayisə edilmiş, fərqlər hesablanmışdır.

## 6. Sorğuların performans analizi

EXPLAIN ANALYZE vasitəsilə sorğunun indeksdən əvvəl və sonra icra planı yoxlanılmışdır.

- İndeksdən əvvəl icra müddəti: 0.0242 saniyə.
- İndeksdən sonra icra müddəti: 0.0106 saniyə.

Hər iki halda Sequential Scan istifadə edilmişdir. Buna görə müddət fərqinin birbaşa indeksdən qaynaqlandığını təsdiqləmək mümkün deyil.

## 7. SQL Injection

İlk olaraq istifadəçi girişinin sorğuya birbaşa əlavə edildiyi təhlükəli SQL nümunəsi hazırlanmışdır. SQL Injection vasitəsilə sorğunun şərti dəyişdirilmiş və bütün tələbələrin məlumatlarının qaytarılması nümayiş etdirilmişdir.

Daha sonra parametrli sorğu tətbiq edilmişdir. Eyni giriş parametr kimi ötürüldükdə SQL Injection uğurlu olmamışdır.