CREATE TABLE finals AS
  SELECT "RSF" AS hall, "61A" as course UNION
  SELECT "Wheeler"    , "61A"           UNION
  SELECT "Pimentel"   , "61A"           UNION
  SELECT "Li Ka Shing", "61A"           UNION
  SELECT "Stanley"    , "61A"           UNION
  SELECT "RSF"        , "61B"           UNION
  SELECT "Wheeler"    , "61B"           UNION
  SELECT "Morgan"     , "61B"           UNION
  SELECT "Wheeler"    , "61C"           UNION
  SELECT "Pimentel"   , "61C"           UNION
  SELECT "Soda 310"   , "61C"           UNION
  SELECT "Soda 306"   , "10"            UNION
  SELECT "RSF"        , "70";

CREATE TABLE sizes AS
  SELECT "RSF" AS room, 900 as seats    UNION
  SELECT "Wheeler"    , 700             UNION
  SELECT "Pimentel"   , 500             UNION
  SELECT "Li Ka Shing", 300             UNION
  SELECT "Stanley"    , 300             UNION
  SELECT "Morgan"     , 100             UNION
  SELECT "Soda 306"   , 80              UNION
  SELECT "Soda 310"   , 40              UNION
  SELECT "Soda 320"   , 30;


CREATE TABLE shared_halls AS
  select hall from finals group by hall having count(distinct course) > 1;

CREATE TABLE sharing AS
  select course, count(distinct hall) as shared
    from finals where hall in shared_halls
    group by course;

CREATE TABLE pairs_raw AS
  SELECT a.room as room1, b.room as room2, a.seats + b.seats as total
    from sizes as a , sizes as b where a.room != b.room and a.room < b.room and total >= 1000 order by total desc;

CREATE TABLE pairs AS
  select room1 || ' and ' || room2 || ' together have ' || total || ' seats'
    from pairs_raw;

CREATE TABLE big AS
  select course from
    finals join sizes on finals.hall = sizes.room group by course having sum(seats) >= 1000 order by sum(seats) desc;

CREATE TABLE remaining AS
  select course, sum(seats) - max(seats) as remaining
    from finals join sizes on hall = room group by course;

