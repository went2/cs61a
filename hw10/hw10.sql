CREATE TABLE parents AS
  SELECT "ace" AS parent, "bella" AS child UNION
  SELECT "ace"          , "charlie"        UNION
  SELECT "daisy"        , "hank"           UNION
  SELECT "finn"         , "ace"            UNION
  SELECT "finn"         , "daisy"          UNION
  SELECT "finn"         , "ginger"         UNION
  SELECT "ellie"        , "finn";

CREATE TABLE dogs AS
  SELECT "ace" AS name, "long" AS fur, 26 AS height UNION
  SELECT "bella"      , "short"      , 52           UNION
  SELECT "charlie"    , "long"       , 47           UNION
  SELECT "daisy"      , "long"       , 46           UNION
  SELECT "ellie"      , "short"      , 35           UNION
  SELECT "finn"       , "curly"      , 32           UNION
  SELECT "ginger"     , "short"      , 28           UNION
  SELECT "hank"       , "curly"      , 31;

CREATE TABLE sizes AS
  SELECT "toy" AS size, 24 AS min, 28 AS max UNION
  SELECT "mini"       , 28       , 35        UNION
  SELECT "medium"     , 35       , 45        UNION
  SELECT "standard"   , 45       , 60;


-- All dogs with parents ordered by decreasing height of their parent
CREATE TABLE by_parent_height AS
   select child from parents join dogs on parents.parent = dogs.name order by height desc;


-- The size of each dog
CREATE TABLE size_of_dogs AS
  select name, size from dogs join sizes on dogs.height > sizes.min and dogs.height <= sizes.max;


-- [Optional] Filling out this helper table is recommended
CREATE TABLE siblings AS
  select a.child as sib1, b.child as sib2 from parents as a 
    join parents as b
      on a.parent = b.parent and a.child != b.child and a.child < b.child;

CREATE TABLE sib_size AS
  select sib1, sib2, s1.size as size1, s2.size as size2 
    from siblings join size_of_dogs as s1, size_of_dogs as s2
      on siblings.sib1 = s1.name and siblings.sib2 = s2.name;

-- Sentences about siblings that are the same size
CREATE TABLE sentences AS
  SELECT 'The two siblings, ' || sib1 || ' and ' || sib2 || ', have the same size: ' || size1 as desc
    from sib_size as s where s.size1 = s.size2;

CREATE TABLE avg_height_by_fur AS
  select fur, avg(height) as avg_height from dogs group by fur;

CREATE TABLE dogs_avg AS
  select name, dogs.fur as fur, height, avg_height from dogs join avg_height_by_fur as avg on dogs.fur = avg.fur;

CREATE TABLE fur_height AS
  select fur, avg_height as avg_h, min(height) as min_h, max(height) as max_h from dogs_avg group by fur;

-- Height range for each fur type where all of the heights differ by no more than 30% from the average height
CREATE TABLE low_variance AS
  select fur, max_h - min_h as height_range from fur_height where min_h >= avg_h * 0.7  and max_h <= avg_h * 1.3;

