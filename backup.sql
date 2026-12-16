--
-- PostgreSQL database dump
--

\restrict RGF7QigyI9ZOitXfofgPJIiOYCl9cfcwWnDgAeLKTC957g368GHu4Hcod6ZKoQ0

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_categorie; Type: TABLE DATA; Schema: django; Owner: radu
--

INSERT INTO django.aplicatie_vestimentara_categorie (id, nume, descriere, culoare, sigla, anotimp) VALUES (1, 'Tricouri', 'Tricouri casual și sport', '#e74c3c', 'fa-shirt', 'vara');
INSERT INTO django.aplicatie_vestimentara_categorie (id, nume, descriere, culoare, sigla, anotimp) VALUES (2, 'Geci', 'Geci și jachete pentru frig', '#2c3e50', 'fa-vest', 'iarna');
INSERT INTO django.aplicatie_vestimentara_categorie (id, nume, descriere, culoare, sigla, anotimp) VALUES (3, 'Pantaloni', 'Blugi și pantaloni de stofă', '#2980b9', 'fa-person', 'tot_anul');
INSERT INTO django.aplicatie_vestimentara_categorie (id, nume, descriere, culoare, sigla, anotimp) VALUES (4, 'Pulovere', 'Pulovere și hanorace', '#8e44ad', 'fa-mitten', 'iarna');
INSERT INTO django.aplicatie_vestimentara_categorie (id, nume, descriere, culoare, sigla, anotimp) VALUES (5, 'Rochii', 'Rochii de zi și de seară', '#e91e63', 'fa-person-dress', 'vara');


--
-- Name: aplicatie_vestimentara_categorie_id_seq; Type: SEQUENCE SET; Schema: django; Owner: radu
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_categorie_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict RGF7QigyI9ZOitXfofgPJIiOYCl9cfcwWnDgAeLKTC957g368GHu4Hcod6ZKoQ0

--
-- PostgreSQL database dump
--

\restrict fl8G5GPsKN1h3jZtOezqAVJ9DdKS1fBmyRiMXTqT92cRIJIraHhZQcpX3NqQRBo

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_brand; Type: TABLE DATA; Schema: django; Owner: radu
--

INSERT INTO django.aplicatie_vestimentara_brand (id, nume, tara_origine, an_infiintare, site_web) VALUES (1, 'Nike', 'SUA', 1964, 'https://www.nike.com');
INSERT INTO django.aplicatie_vestimentara_brand (id, nume, tara_origine, an_infiintare, site_web) VALUES (2, 'Zara', 'Spania', 1975, 'https://www.zara.com');
INSERT INTO django.aplicatie_vestimentara_brand (id, nume, tara_origine, an_infiintare, site_web) VALUES (3, 'Adidas', 'Germania', 1949, 'https://www.adidas.com');
INSERT INTO django.aplicatie_vestimentara_brand (id, nume, tara_origine, an_infiintare, site_web) VALUES (4, 'H&M', 'Suedia', 1947, 'https://www.hm.com');
INSERT INTO django.aplicatie_vestimentara_brand (id, nume, tara_origine, an_infiintare, site_web) VALUES (5, 'Levi''s', 'SUA', 1853, 'https://www.levi.com');


--
-- Name: aplicatie_vestimentara_brand_id_seq; Type: SEQUENCE SET; Schema: django; Owner: radu
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_brand_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict fl8G5GPsKN1h3jZtOezqAVJ9DdKS1fBmyRiMXTqT92cRIJIraHhZQcpX3NqQRBo

--
-- PostgreSQL database dump
--

\restrict N3nHFlYNllaNlP8vbR875HgTuswzYnwiEPnUd8Q61YhLFkel4twOleahSzgPEFX

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_material; Type: TABLE DATA; Schema: django; Owner: radu
--

INSERT INTO django.aplicatie_vestimentara_material (id, nume, "natural", instructiuni_spalare) VALUES (1, 'Bumbac', true, 'Spălare la 40 de grade');
INSERT INTO django.aplicatie_vestimentara_material (id, nume, "natural", instructiuni_spalare) VALUES (2, 'Poliester', false, 'Spălare la 30 de grade');
INSERT INTO django.aplicatie_vestimentara_material (id, nume, "natural", instructiuni_spalare) VALUES (3, 'Lână', true, 'Spălare manuală');
INSERT INTO django.aplicatie_vestimentara_material (id, nume, "natural", instructiuni_spalare) VALUES (4, 'Denim', true, 'Spălare pe dos la 30 de grade');
INSERT INTO django.aplicatie_vestimentara_material (id, nume, "natural", instructiuni_spalare) VALUES (5, 'In', true, 'Spălare la 30 de grade');


--
-- Name: aplicatie_vestimentara_material_id_seq; Type: SEQUENCE SET; Schema: django; Owner: radu
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_material_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict N3nHFlYNllaNlP8vbR875HgTuswzYnwiEPnUd8Q61YhLFkel4twOleahSzgPEFX

--
-- PostgreSQL database dump
--

\restrict vwkkCeu8q6wt0ckDdLumjbXfQ72L7JkRd0oRSkYEA1CuAHYn3Ehn132tRvuzuOV

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_depozit; Type: TABLE DATA; Schema: django; Owner: radu
--

INSERT INTO django.aplicatie_vestimentara_depozit (id, oras, adresa, capacitate) VALUES (1, 'București', 'Str. Industriilor 5', 5000);
INSERT INTO django.aplicatie_vestimentara_depozit (id, oras, adresa, capacitate) VALUES (2, 'Cluj', 'Str. Fabricii 12', 3000);
INSERT INTO django.aplicatie_vestimentara_depozit (id, oras, adresa, capacitate) VALUES (3, 'Iași', 'Bd. Industriei 3', 2000);
INSERT INTO django.aplicatie_vestimentara_depozit (id, oras, adresa, capacitate) VALUES (4, 'Timișoara', 'Calea Aradului 40', 2500);
INSERT INTO django.aplicatie_vestimentara_depozit (id, oras, adresa, capacitate) VALUES (5, 'Constanța', 'Str. Portului 8', 1500);


--
-- Name: aplicatie_vestimentara_depozit_id_seq; Type: SEQUENCE SET; Schema: django; Owner: radu
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_depozit_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict vwkkCeu8q6wt0ckDdLumjbXfQ72L7JkRd0oRSkYEA1CuAHYn3Ehn132tRvuzuOV

--
-- PostgreSQL database dump
--

\restrict tUzLhmNbqVJMaFVLZPJbmQHgvnZkqbGtqrh1B7Ehb5IXVdix5KR7J0b4JDYvAez

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_sectiune; Type: TABLE DATA; Schema: django; Owner: radu
--

INSERT INTO django.aplicatie_vestimentara_sectiune (id, numar, tip_produse, climatizata, depozit_id) VALUES (1, 1, 'tricouri', false, 1);
INSERT INTO django.aplicatie_vestimentara_sectiune (id, numar, tip_produse, climatizata, depozit_id) VALUES (2, 2, 'geci', true, 1);
INSERT INTO django.aplicatie_vestimentara_sectiune (id, numar, tip_produse, climatizata, depozit_id) VALUES (3, 1, 'pantaloni', false, 2);
INSERT INTO django.aplicatie_vestimentara_sectiune (id, numar, tip_produse, climatizata, depozit_id) VALUES (4, 1, 'pulovere', false, 3);
INSERT INTO django.aplicatie_vestimentara_sectiune (id, numar, tip_produse, climatizata, depozit_id) VALUES (5, 1, 'rochii', false, 4);


--
-- Name: aplicatie_vestimentara_sectiune_id_seq; Type: SEQUENCE SET; Schema: django; Owner: radu
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_sectiune_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict tUzLhmNbqVJMaFVLZPJbmQHgvnZkqbGtqrh1B7Ehb5IXVdix5KR7J0b4JDYvAez

--
-- PostgreSQL database dump
--

\restrict NnIuqkRmc9aYOgeMRLfIMWFmTPNpaN2xtcv5HrggmskgUBbo1eErVuTATn655Ok

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_furnizor; Type: TABLE DATA; Schema: django; Owner: radu
--

INSERT INTO django.aplicatie_vestimentara_furnizor (id, nume, email, telefon) VALUES (1, 'Textil Distribution', 'contact@textildistribution.ro', '0721111111');
INSERT INTO django.aplicatie_vestimentara_furnizor (id, nume, email, telefon) VALUES (2, 'Moda Import', 'office@modaimport.ro', '0722222222');
INSERT INTO django.aplicatie_vestimentara_furnizor (id, nume, email, telefon) VALUES (3, 'Euro Fashion Supply', 'sales@eurofashion.ro', '0733333333');
INSERT INTO django.aplicatie_vestimentara_furnizor (id, nume, email, telefon) VALUES (4, 'Denim Partners', 'info@denimpartners.ro', '0744444444');
INSERT INTO django.aplicatie_vestimentara_furnizor (id, nume, email, telefon) VALUES (5, 'Nord Apparel', 'comenzi@nordapparel.ro', '0755555555');


--
-- Name: aplicatie_vestimentara_furnizor_id_seq; Type: SEQUENCE SET; Schema: django; Owner: radu
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_furnizor_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict NnIuqkRmc9aYOgeMRLfIMWFmTPNpaN2xtcv5HrggmskgUBbo1eErVuTATn655Ok

--
-- PostgreSQL database dump
--

\restrict MFm1y913wPwvQoGtwUmdUEIfl9BhkaecErpoG0tHIyh0HAfyL3JVB3n1Lmo4Hv3

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_produs; Type: TABLE DATA; Schema: django; Owner: radu
--

INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, stoc, gen, data_adaugare, in_reducere, marimi, brand_id, categorie_id, imagine, furnizor_id) VALUES (10, 'Rochie de seară', 'Rochie elegantă lungă', 549.99, 5, 'femei', '2026-12-16 04:24:25.919682+02', true, '{S,M}', 4, 5, '', 2);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, stoc, gen, data_adaugare, in_reducere, marimi, brand_id, categorie_id, imagine, furnizor_id) VALUES (9, 'Rochie de vară', 'Rochie ușoară cu imprimeu', 219.99, 20, 'femei', '2026-12-16 04:24:07.751999+02', false, '{XS,S,M}', 2, 5, '', 3);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, stoc, gen, data_adaugare, in_reducere, marimi, brand_id, categorie_id, imagine, furnizor_id) VALUES (8, 'Hanorac cu glugă', 'Hanorac sport cu buzunar', 299.99, 40, 'unisex', '2026-12-16 04:23:42.776594+02', false, '{S,M,L,XL}', 3, 4, '', 2);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, stoc, gen, data_adaugare, in_reducere, marimi, brand_id, categorie_id, imagine, furnizor_id) VALUES (7, 'Pulover de lână', 'Pulover gros cu guler', 259.99, 25, 'unisex', '2026-12-16 04:22:57.553761+02', false, '{M,L,XL}', 2, 4, '', 4);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, stoc, gen, data_adaugare, in_reducere, marimi, brand_id, categorie_id, imagine, furnizor_id) VALUES (6, 'Pantaloni de in', 'Pantaloni lejeri de vară', 189.99, 30, 'femei', '2026-12-16 04:22:37.896451+02', false, '{S,M,L}', 4, 3, '', 5);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, stoc, gen, data_adaugare, in_reducere, marimi, brand_id, categorie_id, imagine, furnizor_id) VALUES (5, 'Blugi 501', 'Blugi drepți clasici', 399.99, 60, 'barbati', '2026-12-16 04:22:15.39348+02', false, '{30,32,34}', 5, 3, '', 4);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, stoc, gen, data_adaugare, in_reducere, marimi, brand_id, categorie_id, imagine, furnizor_id) VALUES (4, 'Geacă de piele', 'Geacă clasică din piele ecologică', 699.99, 8, 'barbati', '2026-12-16 04:21:48.501888+02', false, '{M,L}', 2, 2, '', 3);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, stoc, gen, data_adaugare, in_reducere, marimi, brand_id, categorie_id, imagine, furnizor_id) VALUES (3, 'Geacă de puf', 'Geacă călduroasă de iarnă', 449.99, 15, 'femei', '2026-12-16 04:21:27.306399+02', false, '{S,M}', 2, 2, '', 1);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, stoc, gen, data_adaugare, in_reducere, marimi, brand_id, categorie_id, imagine, furnizor_id) VALUES (2, 'Tricou sport Dri-Fit', 'Tricou pentru alergare', 129.99, 45, 'barbati', '2026-12-16 04:21:03.487856+02', false, '{M,L,XL}', 1, 1, '', 3);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, stoc, gen, data_adaugare, in_reducere, marimi, brand_id, categorie_id, imagine, furnizor_id) VALUES (1, 'Tricou basic alb', 'Tricou simplu din bumbac', 59.99, 120, 'unisex', '2026-12-16 04:20:37.859003+02', false, '{S,M,L,XL}', 4, 1, '', 1);
INSERT INTO django.aplicatie_vestimentara_produs (id, nume, descriere, pret, stoc, gen, data_adaugare, in_reducere, marimi, brand_id, categorie_id, imagine, furnizor_id) VALUES (11, 'Tricou basic alb', 'Alb', 70.00, 10, 'barbati', '2026-12-16 17:25:29.652826+02', false, '{}', 1, 1, '', NULL);


--
-- Name: aplicatie_vestimentara_produs_id_seq; Type: SEQUENCE SET; Schema: django; Owner: radu
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_produs_id_seq', 11, true);


--
-- PostgreSQL database dump complete
--

\unrestrict MFm1y913wPwvQoGtwUmdUEIfl9BhkaecErpoG0tHIyh0HAfyL3JVB3n1Lmo4Hv3

--
-- PostgreSQL database dump
--

\restrict keOfj39FqUPI6iveacQWE9au1yHRmHZSUCCWdXAO1TvFOu53kQG5kJ4ag8qyetY

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_produs_materiale; Type: TABLE DATA; Schema: django; Owner: radu
--

INSERT INTO django.aplicatie_vestimentara_produs_materiale (id, produs_id, material_id) VALUES (1, 1, 1);
INSERT INTO django.aplicatie_vestimentara_produs_materiale (id, produs_id, material_id) VALUES (2, 2, 2);
INSERT INTO django.aplicatie_vestimentara_produs_materiale (id, produs_id, material_id) VALUES (3, 3, 2);
INSERT INTO django.aplicatie_vestimentara_produs_materiale (id, produs_id, material_id) VALUES (4, 4, 2);
INSERT INTO django.aplicatie_vestimentara_produs_materiale (id, produs_id, material_id) VALUES (5, 5, 4);
INSERT INTO django.aplicatie_vestimentara_produs_materiale (id, produs_id, material_id) VALUES (6, 6, 5);
INSERT INTO django.aplicatie_vestimentara_produs_materiale (id, produs_id, material_id) VALUES (7, 7, 3);
INSERT INTO django.aplicatie_vestimentara_produs_materiale (id, produs_id, material_id) VALUES (8, 8, 1);
INSERT INTO django.aplicatie_vestimentara_produs_materiale (id, produs_id, material_id) VALUES (9, 8, 2);
INSERT INTO django.aplicatie_vestimentara_produs_materiale (id, produs_id, material_id) VALUES (10, 9, 5);
INSERT INTO django.aplicatie_vestimentara_produs_materiale (id, produs_id, material_id) VALUES (11, 10, 2);


--
-- Name: aplicatie_vestimentara_produs_materiale_id_seq; Type: SEQUENCE SET; Schema: django; Owner: radu
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_produs_materiale_id_seq', 11, true);


--
-- PostgreSQL database dump complete
--

\unrestrict keOfj39FqUPI6iveacQWE9au1yHRmHZSUCCWdXAO1TvFOu53kQG5kJ4ag8qyetY

--
-- PostgreSQL database dump
--

\restrict EeqyHqgj28TObwKnRQIUpHmgF5HB6zfipuwycDxQTBDLiOVfKSvcvlJaXHNqQTt

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_produs_sectiuni; Type: TABLE DATA; Schema: django; Owner: radu
--

INSERT INTO django.aplicatie_vestimentara_produs_sectiuni (id, produs_id, sectiune_id) VALUES (1, 1, 1);
INSERT INTO django.aplicatie_vestimentara_produs_sectiuni (id, produs_id, sectiune_id) VALUES (2, 2, 1);
INSERT INTO django.aplicatie_vestimentara_produs_sectiuni (id, produs_id, sectiune_id) VALUES (3, 3, 2);
INSERT INTO django.aplicatie_vestimentara_produs_sectiuni (id, produs_id, sectiune_id) VALUES (4, 4, 2);
INSERT INTO django.aplicatie_vestimentara_produs_sectiuni (id, produs_id, sectiune_id) VALUES (5, 5, 3);
INSERT INTO django.aplicatie_vestimentara_produs_sectiuni (id, produs_id, sectiune_id) VALUES (6, 6, 3);
INSERT INTO django.aplicatie_vestimentara_produs_sectiuni (id, produs_id, sectiune_id) VALUES (7, 7, 4);
INSERT INTO django.aplicatie_vestimentara_produs_sectiuni (id, produs_id, sectiune_id) VALUES (8, 8, 4);
INSERT INTO django.aplicatie_vestimentara_produs_sectiuni (id, produs_id, sectiune_id) VALUES (9, 9, 5);
INSERT INTO django.aplicatie_vestimentara_produs_sectiuni (id, produs_id, sectiune_id) VALUES (10, 10, 5);


--
-- Name: aplicatie_vestimentara_produs_sectiuni_id_seq; Type: SEQUENCE SET; Schema: django; Owner: radu
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_produs_sectiuni_id_seq', 10, true);


--
-- PostgreSQL database dump complete
--

\unrestrict EeqyHqgj28TObwKnRQIUpHmgF5HB6zfipuwycDxQTBDLiOVfKSvcvlJaXHNqQTt

--
-- PostgreSQL database dump
--

\restrict 4q7mlUcsReNXzb03T5skRey6msI0VRfWJVaWNG64hhRthkKSePeXwUaGhtuTiAs

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_campanie; Type: TABLE DATA; Schema: django; Owner: radu
--

INSERT INTO django.aplicatie_vestimentara_campanie (id, nume, data_inceput, data_sfarsit, buget) VALUES (1, 'Back to School', '2026-09-01', '2026-09-30', 5000.00);
INSERT INTO django.aplicatie_vestimentara_campanie (id, nume, data_inceput, data_sfarsit, buget) VALUES (2, 'Colecția de iarnă', '2026-11-01', '2027-01-09', 8000.00);
INSERT INTO django.aplicatie_vestimentara_campanie (id, nume, data_inceput, data_sfarsit, buget) VALUES (3, 'Vara la mare', '2026-06-01', '2026-07-31', 6000.00);
INSERT INTO django.aplicatie_vestimentara_campanie (id, nume, data_inceput, data_sfarsit, buget) VALUES (4, 'Black Friday', '2026-11-20', '2026-11-30', 10000.00);
INSERT INTO django.aplicatie_vestimentara_campanie (id, nume, data_inceput, data_sfarsit, buget) VALUES (5, 'Sport activ', '2026-03-11', '2026-05-21', 4000.00);


--
-- Name: aplicatie_vestimentara_campanie_id_seq; Type: SEQUENCE SET; Schema: django; Owner: radu
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_campanie_id_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict 4q7mlUcsReNXzb03T5skRey6msI0VRfWJVaWNG64hhRthkKSePeXwUaGhtuTiAs

--
-- PostgreSQL database dump
--

\restrict 2xgLMieMBtLAxX42AlVibjeEVddruaIuxI1EuCGzGkx8tv0d5lnfBeQwSbUDxa0

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: aplicatie_vestimentara_campanie_produse; Type: TABLE DATA; Schema: django; Owner: radu
--

INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (1, 1, 8);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (2, 1, 1);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (3, 1, 5);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (4, 2, 3);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (5, 2, 4);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (6, 2, 7);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (7, 3, 9);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (8, 3, 6);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (9, 4, 1);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (10, 4, 2);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (11, 4, 3);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (12, 4, 4);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (13, 4, 5);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (14, 4, 6);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (15, 4, 7);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (16, 4, 8);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (17, 4, 9);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (18, 4, 10);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (19, 5, 8);
INSERT INTO django.aplicatie_vestimentara_campanie_produse (id, campanie_id, produs_id) VALUES (20, 5, 2);


--
-- Name: aplicatie_vestimentara_campanie_produse_id_seq; Type: SEQUENCE SET; Schema: django; Owner: radu
--

SELECT pg_catalog.setval('django.aplicatie_vestimentara_campanie_produse_id_seq', 20, true);


--
-- PostgreSQL database dump complete
--

\unrestrict 2xgLMieMBtLAxX42AlVibjeEVddruaIuxI1EuCGzGkx8tv0d5lnfBeQwSbUDxa0

