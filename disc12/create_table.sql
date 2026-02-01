CREATE TABLE pizzas AS
  SELECT 'Artichoke' AS name, 12 AS open, 15 AS close UNION
  SELECT 'La Val''s'         , 11        , 22          UNION
  SELECT 'Sliver'           , 11        , 20          UNION
  SELECT 'Cheeseboard'      , 16        , 23          UNION
  SELECT 'Emilia''s'         , 13        , 18;

CREATE TABLE meals AS
  SELECT 'breakfast' AS meal, 11 AS time UNION
  SELECT 'lunch'            , 13         UNION
  SELECT 'dinner'           , 19         UNION
  SELECT 'snack'            , 22;

-- Create a opening table with the names of all pizza places that open before 13 o'clock, listed in reverse alphabetical order.
create table opening as
  select name from pizzas where open < 13 order by name desc;

-- Create a table study with two columns, the name of each pizza place and the duration of the study session you would have if you studied there (the difference between when it opens and 14 o'clock)
create table duration as
  select name, max(14-open, 0) as duration from pizzas order by duration desc;

-- Create a late table with one column named status that has a sentence describing the closing time of each pizza place that closes at or after snack time
create table late as
  select name || ' closes at ' || close as status from
    pizzas join meals on meal = 'snack' and close >= time;

select m1.meal as first, m2.meal as second, m1.time as first_time, m2.time as second_time, name, open, close from
  meals as m1, meals as m2, pizzas where m2.time - m1.time > 6 and m1.time >= open and m2.time <= close;