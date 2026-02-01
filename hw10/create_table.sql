CREATE TABLE parents AS
  SELECT 'ace' AS parent, 'bella' AS child UNION
  SELECT 'ace'          , 'charlie'        UNION
  SELECT 'daisy'        , 'hank'           UNION
  SELECT 'finn'         , 'ace'            UNION
  SELECT 'finn'         , 'daisy'          UNION
  SELECT 'finn'         , 'ginger'         UNION
  SELECT 'ellie'        , 'finn';

CREATE TABLE dogs AS
  SELECT 'ace' AS name, 'long' AS fur, 26 AS height UNION
  SELECT 'bella'      , 'short'      , 52           UNION
  SELECT 'charlie'    , 'long'       , 47           UNION
  SELECT 'daisy'      , 'long'       , 46           UNION
  SELECT 'ellie'      , 'short'      , 35           UNION
  SELECT 'finn'       , 'curly'      , 32           UNION
  SELECT 'ginger'     , 'short'      , 28           UNION
  SELECT 'hank'       , 'curly'      , 31;

CREATE TABLE sizes AS
  SELECT 'toy' AS size, 24 AS min, 28 AS max UNION
  SELECT 'mini'       , 28       , 35        UNION
  SELECT 'medium'     , 35       , 45        UNION
  SELECT 'standard'   , 45       , 60;