1. Média de Temperatura por Dispositivo

Esta view permite comparar o desempenho térmico de cada sensor individualmente.

SQL
CREATE OR REPLACE VIEW avg_temp_por_dispositivo AS
SELECT "room_id/id" AS device_id, AVG(temp) AS avg_temp
FROM temperature_readings
GROUP BY "room_id/id";

2. Contagem de Leituras por Hora

Esta view é essencial para entender os períodos de maior atividade dos sensores ao longo do dia.

SQL
CREATE OR REPLACE VIEW leituras_por_hora AS
SELECT EXTRACT(HOUR FROM CAST(noted_date AS TIMESTAMP)) AS hora, COUNT(*) AS contagem
FROM temperature_readings
GROUP BY EXTRACT(HOUR FROM CAST(noted_date AS TIMESTAMP))
ORDER BY hora;

3. Temperaturas Máximas e Mínimas por Dia

Esta visualização é crucial para detetar anomalias ou picos térmicos em datas específicas.

SQL
CREATE OR REPLACE VIEW temp_max_min_por_dia AS
SELECT CAST(noted_date AS DATE) AS data, MAX(temp) AS temp_max, MIN(temp) AS temp_min
FROM temperature_readings
GROUP BY CAST(noted_date AS DATE)
ORDER BY data;
