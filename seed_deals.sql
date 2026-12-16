BEGIN;

CREATE TEMP TABLE mgr AS
    SELECT id, row_number() OVER (ORDER BY id) AS n FROM users WHERE role = 'MANAGER';

CREATE TEMP TABLE cust AS
    SELECT id, row_number() OVER (ORDER BY id) AS n FROM customers;

INSERT INTO deals (name, customer_id, responsible_id, price, stage, description)
SELECT
    v.name,
    c.id,
    m.id,
    v.price,
    v.stage::dealstage,
    v.description
FROM (VALUES
    ('CRM Implementation', 1, 1, 24000, 'SIGNED', 'Full CRM rollout for the sales team'),
    ('Annual Support Contract', 2, 4, 12000, 'SIGNED', 'Premium support, 12 months'),
    ('Hardware Supply', 3, 2, 48500, 'NEGOTIATIONS', 'Laptops and monitors for the new office'),
    ('Website Redesign', 4, 5, 15000, 'DRAFT', 'New corporate website'),
    ('Cloud Migration', 5, 6, 72000, 'NEGOTIATIONS', 'Move infrastructure to the cloud'),
    ('Security Audit', 6, 6, 9500, 'CLOSED', 'Annual penetration test'),
    ('Office Supplies Contract', 7, 1, 3200, 'SIGNED', NULL),
    ('Marketing Campaign Q3', 8, 5, 18000, 'DRAFT', 'Digital campaign across three channels'),
    ('ERP Integration', 9, 3, 64000, 'NEGOTIATIONS', 'Integrate CRM with the ERP system'),
    ('Staff Training Program', 10, 8, 7800, 'SIGNED', 'Onboarding training for 40 employees'),
    ('Logistics Optimization', 11, 2, 33000, 'CLOSED', 'Route planning software'),
    ('Data Analytics Dashboard', 12, 7, 21500, 'DRAFT', NULL),
    ('Mobile App Development', 13, 6, 85000, 'NEGOTIATIONS', 'iOS and Android customer app'),
    ('Network Upgrade', 14, 4, 27000, 'SIGNED', 'New switches and Wi-Fi coverage'),
    ('Accounting Software', 15, 3, 11000, 'CLOSED', 'Licenses for the finance team'),
    ('Customer Portal', 16, 1, 39000, 'DRAFT', 'Self-service portal for clients'),
    ('Equipment Leasing', 17, 7, 56000, 'NEGOTIATIONS', '36-month lease of warehouse equipment'),
    ('Backup and Recovery', 18, 8, 14500, 'SIGNED', 'Daily backups with 30-day retention'),
    ('Brand Identity Package', 19, 5, 8900, 'CLOSED', NULL),
    ('Helpdesk Setup', 20, 4, 16500, 'SIGNED', 'Ticketing system and SLA configuration'),
    ('Payment Gateway Integration', 21, 3, 22000, 'DRAFT', 'Card and bank transfer payments'),
    ('Warehouse Automation', 22, 2, 91000, 'NEGOTIATIONS', 'Conveyor and scanning systems'),
    ('Quarterly Consulting', 23, 1, 6000, 'CLOSED', 'Process review and recommendations'),
    ('Video Conferencing Rooms', 24, 6, 19500, 'SIGNED', 'Three meeting rooms equipped'),
    ('Compliance Documentation', 25, 7, 5400, 'DRAFT', NULL)
) AS v(name, cust_n, mgr_n, price, stage, description)
JOIN cust c ON c.n = v.cust_n
JOIN mgr  m ON m.n = v.mgr_n;

COMMIT;
