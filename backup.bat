@ECHO OFF
IF EXIST backup.sql DEL backup.sql
SET PGPASSWORD=puchinita
ECHO Realizam procesarea tabelelor
(FOR %%t IN ("aplicatie_vestimentara_categorie" "aplicatie_vestimentara_brand" "aplicatie_vestimentara_material" "aplicatie_vestimentara_depozit" "aplicatie_vestimentara_sectiune" "aplicatie_vestimentara_furnizor" "aplicatie_vestimentara_produs" "aplicatie_vestimentara_produs_materiale" "aplicatie_vestimentara_produs_sectiuni" "aplicatie_vestimentara_campanie" "aplicatie_vestimentara_campanie_produse") DO (
    ECHO Tabelul %%t
    "C:\Program Files\PostgreSQL\19\bin\pg_dump.exe" --column-inserts --data-only --inserts -h localhost -U radu -p 5432 --schema django -d magazin_db -t %%t >> backup.sql
))
SET PGPASSWORD=