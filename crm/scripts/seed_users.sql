CREATE EXTENSION IF NOT EXISTS pgcrypto;

BEGIN;

INSERT INTO users (first_name, last_name, role, department, email, hashed_password)
SELECT
    v.first_name,
    v.last_name,
    v.role::userrole,
    v.department,
    v.email,
    crypt('Password123!', gen_salt('bf'))
FROM (VALUES
    -- managers
    ('Emily','Carter','MANAGER','Sales','emily.carter@crmdemo.com'),
    ('Daniel','Brooks','MANAGER','Sales','daniel.brooks@crmdemo.com'),
    ('Sophia','Turner','MANAGER','Finance','sophia.turner@crmdemo.com'),
    ('Michael','Reed','MANAGER','Support','michael.reed@crmdemo.com'),
    ('Olivia','Hayes','MANAGER','Sales','olivia.hayes@crmdemo.com'),
    ('James','Foster','MANAGER','Dev','james.foster@crmdemo.com'),
    ('Hannah','Price','MANAGER','Finance','hannah.price@crmdemo.com'),
    ('Ethan','Cole','MANAGER','Support','ethan.cole@crmdemo.com'),
    -- regular users
    ('Liam','Parker','USER','Dev','liam.parker@crmdemo.com'),
    ('Ava','Mitchell','USER','Sales','ava.mitchell@crmdemo.com'),
    ('Noah','Bennett','USER','Support','noah.bennett@crmdemo.com'),
    ('Isabella','Ward','USER','Finance','isabella.ward@crmdemo.com'),
    ('Lucas','Morgan','USER','Dev','lucas.morgan@crmdemo.com'),
    ('Mia','Cooper','USER','Sales','mia.cooper@crmdemo.com'),
    ('Mason','Bailey','USER','Support','mason.bailey@crmdemo.com'),
    ('Charlotte','Rivera','USER','Finance','charlotte.rivera@crmdemo.com'),
    ('Logan','Gray','USER','Dev','logan.gray@crmdemo.com'),
    ('Amelia','Hughes','USER','Sales','amelia.hughes@crmdemo.com'),
    ('Jacob','Murphy','USER','Support','jacob.murphy@crmdemo.com'),
    ('Harper','Kelly','USER','Finance','harper.kelly@crmdemo.com'),
    ('Elijah','Howard','USER','Dev','elijah.howard@crmdemo.com'),
    ('Evelyn','Ross','USER','Sales','evelyn.ross@crmdemo.com'),
    ('Henry','Powell','USER','Support','henry.powell@crmdemo.com'),
    ('Abigail','Long','USER','Finance','abigail.long@crmdemo.com'),
    ('Sebastian','Patterson','USER','Dev','sebastian.patterson@crmdemo.com'),
    ('Ella','Sanders','USER','Sales','ella.sanders@crmdemo.com'),
    ('Jack','Russell','USER','Support','jack.russell@crmdemo.com'),
    ('Scarlett','Butler','USER','Finance','scarlett.butler@crmdemo.com'),
    ('Owen','Simmons','USER','Dev','owen.simmons@crmdemo.com'),
    ('Grace','Barnes','USER','Sales','grace.barnes@crmdemo.com'),
    ('Wyatt','Fisher','USER','Support','wyatt.fisher@crmdemo.com'),
    ('Chloe','Henderson','USER','Finance','chloe.henderson@crmdemo.com'),
    ('Carter','Coleman','USER','Dev','carter.coleman@crmdemo.com'),
    ('Lily','Jenkins','USER','Sales','lily.jenkins@crmdemo.com'),
    ('Luke','Perry','USER','Support','luke.perry@crmdemo.com'),
    ('Zoe','Cunningham','USER','Finance','zoe.cunningham@crmdemo.com'),
    ('Isaac','Webb','USER','Dev','isaac.webb@crmdemo.com'),
    ('Nora','Stephens','USER','Sales','nora.stephens@crmdemo.com'),
    ('Dylan','Ford','USER','Support','dylan.ford@crmdemo.com'),
    ('Layla','Hunt','USER','Finance','layla.hunt@crmdemo.com')
) AS v(first_name, last_name, role, department, email);

COMMIT;
