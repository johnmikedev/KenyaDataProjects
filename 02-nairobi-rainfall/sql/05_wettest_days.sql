-- The ten wettest single days on record.
SELECT day, rain_mm
FROM daily
ORDER BY rain_mm DESC
LIMIT 10;
