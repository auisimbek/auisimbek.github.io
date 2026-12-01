SELECT title, signed_year, subject 
FROM treaties 
WHERE country_id = 1;


SELECT title, signed_year, status 
FROM treaties 
ORDER BY signed_year DESC;


SELECT COUNT(*) AS total_treaties 
FROM treaties;


SELECT c.name, COUNT(t.treaty_id) AS treaties_count
FROM countries c
JOIN treaties t ON c.country_id = t.country_id
GROUP BY c.name
ORDER BY treaties_count DESC;


SELECT t.title, c.name AS country, t.subject, t.signed_year
FROM treaties t
JOIN countries c ON t.country_id = c.country_id
ORDER BY t.signed_year DESC;