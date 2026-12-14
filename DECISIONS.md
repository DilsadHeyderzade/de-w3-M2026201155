
# Texniki Qərarlar

## 1. Fakt Cədvəlinin Səviyyəsi (Grain)

fact_events cədvəlinin hər sətri bir tələbənin müəyyən tarixdə, müəyyən filialda kursa qeydiyyat hadisəsini əks etdirir.

Yəni hər bir sətir bir qeydiyyat əməliyyatını göstərir.

## 2. Surroqat Açarlar (Surrogate Keys)

Ölçü cədvəllərində mənbə sistemindəki ID-lərlə yanaşı, unikal surroqat açarlardan (person_key və item_key) istifadə edilmişdir.

Bu yanaşma hər bir qeydin unikal müəyyən edilməsinə və tarixi dəyişikliklərin izlənilməsinə imkan verir.

## 3. SCD Type 2

dim_person cədvəlində tələbələrin filial və tarif dəyişikliklərinin tarixçəsini qorumaq üçün SCD Type 2 seçilmişdir.

Hər dəyişiklik zamanı şəxsin yeni versiyası yaradılır. Versiyaların izlənilməsi üçün valid_from, valid_to və is_current sütunlarından istifadə edilir.

## 4. İmtina Edilmiş Alternativ

SCD Type 1 yanaşması da nəzərdən keçirilmiş, lakin əvvəlki məlumatları yenisi ilə əvəz etdiyi üçün seçilməmişdir.

Bu halda tələbələrin əvvəlki filial və tarif məlumatları itirilə bilərdi. Buna görə tarixi məlumatları qoruyan SCD Type 2 yanaşmasına üstünlük verilmişdir.
