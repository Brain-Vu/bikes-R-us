#   import numpy as np
#   import mysql.connector
#   mydb = mysql.connector.connect(
#       host = "",
#       user = "",
#       password = ""
#   )

## Creating tables

TABLES = {}
TABLES['User'] = (
    "CREATE TABLE `User` ("
    "   `username` VARCHAR(12) NOT NULL,"
    "   `bike_interest` VARCHAR(6),"            ## Racing, Casual, Commute
    "   `experience_level` VARCHAR(12),"           ## Beginner, Amateur, Intermediate, Professional
    "   `bike_discipline VARCHAR(10),"                ## Road, Track, Gravel, BMX, Cyclocross, Mountain
    "   `privacy_setting VARCHAR(7) NOT NULL,"    ## Public, Private
    "   PRIMARY KEY (`username`)"
    ") ENGINE=InnoDB"
)

TABLES['Group'] = (
    "CREATE TABLE `Group` ("
    "   `group_id` INT NOT NULL,"
    "   `creator` VARCHAR(12) NOT NULL,"
    "   `group_name` VARCHAR(15) NOT NULL,"
##    "   `icon BLOB,"
    "   PRIMARY KEY (`group_id`),"
    "   FOREIGN KEY (`creator`) REFERENCES `User`(`username`)"
    ") ENGINE=InnoDB"
)

TABLES['MemberList'] = (
    "CREATE TABLE `MemberList` ("
    "   `username` VARCHAR(12) NOT NULL,"
    "   `group_id` VARCHAR(15) NOT NULL,"
    "   PRIMARY KEY (`username`, `group_id`),"
    "   FOREIGN KEY (`username`) REFERENCES `User`(`username`)"
    "   FOREIGN KEY (`group_id`) REFERENCES `Group`(`group_id`)"
    ") ENGINE=InnoDB"
)

TABLES['Post'] = (
    "CREATE TABLE `Post` ("
    "   `post_id` INT NOT NULL,"
    "   `title` VARCHAR(30) NOT NULL,"
    "   `description` VARCHAR(120) NOT NULL,"
##    "   `linked_media` BLOB,"
    "   `poster` VARCHAR(12) NOT NULL,"
    "   `group_id` INT NOT NULL,"
    "   `search_tag_1` VARCHAR(15),"
    "   `search_tag_2` VARCHAR(15),"
    "   `search_tag_3` VARCHAR(15),"
##    "   `icon BLOB,"
    "   PRIMARY KEY (`post_id`),"
    "   FOREIGN KEY (`poster`) REFERENCES `User`(`username`),"
    "   FOREIGN KEY (`group_id`) REFERENCES `Group`(`group_id`)"
    ") ENGINE=InnoDB"
)

## def create_tables(cursor)

## def insert_data(cursor, tableName)

## def update_table(cursor, tableName)

##def startup():
##    cursor = mydb.cursor

    ## delete tables if exists
    ## create_tables(cursor)
    
    ## Code for inserting things goes here
    ## insert_data(cursor, "")
    
    ## Code for querying data goes here
    ## update_table(cursor, "")
    
    ## Print query results here
    
    ## Code for writing new data goes here
    
##    cursor.close()