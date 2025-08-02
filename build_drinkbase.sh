#!/bin/bash

set -eu
set nopipefail

DATABASE="drinkbase.db"
DRINKBASE="$(pwd)/$DATABASE"

if [[ -f $DRINKBASE ]]; then
  find . -name $DATABASE -delete
fi

sqlite3 $DRINKBASE < sql/init.sql
