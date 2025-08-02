/* createDB.sql -- creates SQLITE database & tables for drinkbase API */

--units: conversion rates for unit to ounces
CREATE TABLE units (
  unit VARCHAR(40) NOT NULL PRIMARY KEY,
  conversion REAL
);

--style: characteristics of types of drinks
CREATE TABLE style (
  style VARCHAR(40) NOT NULL PRIMARY KEY,
  melt REAL NOT NULL,
  description TEXT
);

--ingredients: info on each drink ingredient
CREATE TABLE ingredients (
  ingredient VARCHAR(40) NOT NULL PRIMARY KEY,
  ingClass VARCHAR(40) NOT NULL,
  ingAbv REAL NOT NULL,
  sweetness REAL,
  brightness REAL
);

--prep: how to build the drink
CREATE TABLE prep (
  name VARCHAR(40) NOT NULL PRIMARY KEY,
  style VARCHAR(40) NOT NULL,
  glass VARCHAR(40) NOT NULL,
  garnish VARCHAR(50) NOT NULL,
  notes TEXT,
  FOREIGN KEY(style) REFERENCES style (style)
);

--recipes: quantity of ingredients in each drink
CREATE TABLE recipes (
  name VARCHAR(40) NOT NULL,
  ingredient VARCHAR(40) NOT NULL,
  unit VARCHAR(40) NOT NULL,
  amount REAL NOT NULL,
  PRIMARY KEY (name, ingredient),
  FOREIGN KEY (ingredient) REFERENCES ingredients (ingredient),
  FOREIGN KEY (name) REFERENCES prep (name),
  FOREIGN KEY (unit) REFERENCES units (unit)
);
--add the data from csv files
.mode csv
.headers on
.import sql/units.csv units
.import sql/style.csv style
.import sql/ingredients.csv ingredients
.import sql/prep.csv prep
.import sql/recipes.csv recipes --skip 1
