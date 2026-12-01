```sql
CREATE VIEW above_avg_genre_penayangan AS
WITH genre_count AS (
	SELECT
	  fg.genre AS "nama_genre",
	  COUNT(*) AS "jumlah_penayangan"
	FROM
		_film_has_genre fg
		JOIN _penayangan p ON fg.idfilm = p.idfilm
	GROUP BY fg.genre
)

SELECT *
FROM genre_count
WHERE jumlah_penayangan > (SELECT AVG(jumlah_penayangan) FROM genre_count)
ORDER BY jumlah_penayangan DESC;
```

```sql
WITH film_tahun_baru AS (
  SELECT
    p.idfilm,
    p.idstudio,
    p.waktumulai
  FROM _penayangan p
  JOIN _film f ON p.idfilm = f.idfilm
  WHERE 
	p.waktumulai BETWEEN '2011-01-01' AND '2011-01-02'
    AND f.imdbrating >= 7
  LIMIT 1
),

kursi_pilihan AS (
  SELECT 'A1' AS idkursi
  UNION ALL
  SELECT 'A2' AS idkursi
)

INSERT INTO _reservasi (
  idfilm,
  idstudio,
  waktumulai,
  idkursi,
  idpelanggan
)

SELECT
  ftb.idfilm,
  ftb.idstudio,
  ftb.waktumulai,
  kp.idkursi,
  p.idpelanggan
FROM film_tahun_baru ftb
CROSS JOIN kursi_pilihan kp
JOIN _pelanggan p ON p.namapelanggan = 'Veronica Doheny';
```

```sql
UPDATE _film f
SET imdbrating = 6.00
FROM 
(
  SELECT
    idfilm,
    COUNT(*) AS jumlah_penonton
  FROM _reservasi
  GROUP BY idfilm
  HAVING COUNT(*) > 500
) p
WHERE f.idfilm = p.idfilm
  AND f.imdbrating < 6.00;
```

```postgresql
ALTER TABLE _film ADD PRIMARY KEY (idfilm);

ALTER TABLE _studio ADD PRIMARY KEY (idstudio);

CREATE TABLE SPG (
	idkaryawan INTEGER PRIMARY KEY,
	idstudio SMALLINT NOT NULL REFERENCES _studio(idstudio),
	idfilm SMALLINT NOT NULL REFERENCES _film(idfilm)
);
```

```postgresql
ALTER TABLE _film
ADD COLUMN jumlahpenonton INTEGER NOT NULL DEFAULT 0;

CREATE FUNCTION incr_jumlah_penonton()
RETURNS TRIGGER AS $$
BEGIN
  UPDATE _film
  SET jumlahpenonton = jumlahpenonton + 1
  WHERE idfilm = NEW.idfilm;
  
  RETURN NEW;
 END;
 $$ LANGUAGE plpgsql;
 
CREATE TRIGGER trigger_update_jumlah_penonton
AFTER INSERT ON _reservasi
FOR EACH ROW
EXECUTE FUNCTION incr_jumlah_penonton();
```

```postgresql
CREATE OR REPLACE FUNCTION autofill_waktumulai()
RETURNS TRIGGER AS $$
BEGIN
  IF NEW.waktumulai IS NULL THEN
    SELECT p.waktumulai
    INTO NEW.waktumulai
    FROM _penayangan p
    WHERE 
	    p.idfilm = NEW.idfilm
		AND p.idstudio = NEW.idstudio
    ORDER BY p.waktumulai::timestamp
    LIMIT 1;
  END IF;

  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_autofill_waktumulai
BEFORE INSERT ON _reservasi
FOR EACH ROW
EXECUTE FUNCTION autofill_waktumulai();
```
![[Pasted image 20260917201224.png]]

