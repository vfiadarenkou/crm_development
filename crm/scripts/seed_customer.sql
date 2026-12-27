INSERT INTO customers (name, phone, email, website, address)
SELECT
    c.company,
    '+1 (' || (ARRAY['617','512','303','206','312','503'])[1 + g % 6] || ') '
        || (200 + (g * 37) % 700)::text || '-'
        || lpad(((g * 7919) % 10000)::text, 4, '0'),
    'info@' || c.domain,
    'www.' || c.domain,
    ((g % 90) + 1)::text || ' '
        || (ARRAY['Main St','Oak Ave','Maple Dr','Cedar Ln','Pine St','Elm St','Lake Rd'])[1 + g % 7]
        || ', '
        || (ARRAY['Boston','Austin','Denver','Seattle','Chicago','Portland'])[1 + g % 6]
FROM generate_series(1, 35) AS g
CROSS JOIN LATERAL (
    SELECT
        x.pre || ' ' || x.suf AS company,
        lower(x.pre || x.suf) || '.com' AS domain
    FROM (
        SELECT
            (ARRAY['Nova','Prime','Alpha','Vector','Granit',
                   'Zenit','Orbit','Delta','Lumen','Atlas'])[1 + (g - 1) % 10] AS pre,
            (ARRAY['Logistics','Trade','Systems','Consulting',
                   'Media','Build','Foods'])[1 + (g - 1) % 7] AS suf
    ) x
) c;
