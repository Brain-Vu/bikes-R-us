import mysql.connector
from mysql.connector import Error
import os

## Credential Data
db_host = "cssql.seattleu.edu"
db_user = "ll_bvu1"
db_pass = "YCN+vfj4/vTS1IMv"
db_name = "ll_bvu1"

def drop_tables():
    # The try, except, finally block in Python is all about handling errors safely and making sure resources are cleaned up
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )

        if connection.is_connected():
            print("Connected to MySQL")
            # In Python’s MySQL libraries (like mysql-connector-python), a cursor is essentially your tool for interacting with the database
            cursor = connection.cursor()
            
            ## Drop tables if exists
            drop_table_query1 = """
            DROP TABLE IF EXISTS USER
            """
            drop_table_query2 = """
            DROP TABLE IF EXISTS GROUP_X
            """

            drop_table_query3 = """
            DROP TABLE IF EXISTS MEMBER_LIST
            """
            
            drop_table_query4 = """
            DROP TABLE IF EXISTS POST
            """

            drop_table_query5 = """
            DROP TABLE IF EXISTS CREATION
            """
            
            drop_table_query6 = """
            DROP TABLE IF EXISTS BIKE_PART
            """
                
            drop_table_query7 = """
            DROP TABLE IF EXISTS STEERING_PART
            """
                
            drop_table_query8 = """
            DROP TABLE IF EXISTS TIRE_PART
            """
                
            drop_table_query9 = """
            DROP TABLE IF EXISTS BIKE_CONTENTS
            """
                    
            cursor.execute(drop_table_query9)
            cursor.execute(drop_table_query8)
            cursor.execute(drop_table_query7)
            cursor.execute(drop_table_query6)
            cursor.execute(drop_table_query5)
            cursor.execute(drop_table_query4)
            cursor.execute(drop_table_query3)
            cursor.execute(drop_table_query2)
            cursor.execute(drop_table_query1)
    except Error as e:
        print("Error:", e)
    
    finally:
        ## Terminate Connection
        cursor.close()
        connection.close()
        print("MySQL connection closed")

def print_tables():
    # The try, except, finally block in Python is all about handling errors safely and making sure resources are cleaned up
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )

        if connection.is_connected():
            print("Connected to MySQL")
            # In Python’s MySQL libraries (like mysql-connector-python), a cursor is essentially your tool for interacting with the database
            cursor = connection.cursor()

            table_names = ["USER", "GROUP_X", "MEMBER_LIST", "POST", "CREATION", "BIKE_PART", "STEERING_PART", "TIRE_PART", "BIKE_CONTENTS"]
    
            for table_name in table_names:
                print_table_query = "SELECT * FROM " + table_name + ";";    
                cursor.execute(print_table_query)
                rows = cursor.fetchall()
                print(f"\n{table_name}:")
                print("Columns:", cursor.column_names)
                for row in rows:
                    print(row)

    except Error as e:
        print("Error:", e)
    
    finally:
        ## Terminate Connection
        cursor.close()
        connection.close()
        print("MySQL connection closed")
        
def create_tables():
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )

        if connection.is_connected():
            print("Connected to MySQL")
            # In Python’s MySQL libraries (like mysql-connector-python), a cursor is essentially your tool for interacting with the database
            cursor = connection.cursor()

        ## Creating Tables

        # The triple quotes (""" or ''') in Python are used for multi-line strings. 
        # They let you write a string that spans multiple lines without needing \n or concatenation.
        create_table_query = """
        CREATE TABLE IF NOT EXISTS USER(
            username VARCHAR(30) UNIQUE NOT NULL,
            bike_interest VARCHAR(30),
            exp_level VARCHAR(20),
            bike_discipline VARCHAR(20),
            privacy_setting VARCHAR(10) NOT NULL,
            PRIMARY KEY(username)
        )
        """
        create_table_query2 = """ 
        CREATE TABLE IF NOT EXISTS GROUP_X(
            group_ID CHAR(20) UNIQUE NOT NULL,
            group_creator VARCHAR(30) NOT NULL,
            group_name VARCHAR(30),
            icon NVARCHAR(2083),
            PRIMARY KEY(group_ID),
            FOREIGN KEY(group_creator) REFERENCES USER(username) ON UPDATE CASCADE ON DELETE CASCADE
        )    
        """
        create_table_query3 = """
        CREATE TABLE IF NOT EXISTS MEMBER_LIST(
            username VARCHAR(30) NOT NULL,
            group_ID CHAR(20) NOT NULL,
            PRIMARY KEY(username, group_ID),
            FOREIGN KEY(group_ID) REFERENCES GROUP_X(group_ID) ON UPDATE CASCADE ON DELETE CASCADE,
            FOREIGN KEY(username) REFERENCES USER(username) ON UPDATE CASCADE ON DELETE CASCADE
        )    
        """
        create_table_query4 = """
        CREATE TABLE IF NOT EXISTS POST(
            post_ID CHAR(20) UNIQUE NOT NULL,
            title VARCHAR(30),
            description VARCHAR(300),
            media_link NVARCHAR(2083),
            poster VARCHAR(30), 
            group_ID CHAR(20) UNIQUE NOT NULL,
            searchtag_1 VARCHAR(30),
            searchtag_2 VARCHAR(30),
            searchtag_3 VARCHAR(30),
            PRIMARY KEY(post_ID),
            FOREIGN KEY(poster) REFERENCES USER(username) ON UPDATE CASCADE ON DELETE CASCADE,
            FOREIGN KEY(group_ID) REFERENCES GROUP_X(group_ID) ON UPDATE CASCADE ON DELETE CASCADE
        )
        """
        create_table_query5 = """
        CREATE TABLE IF NOT EXISTS CREATION(
            creation_ID CHAR(20) UNIQUE NOT NULL,
            creation_creator VARCHAR(30) NOT NULL,
            name VARCHAR(20) NOT NULL,
            PRIMARY KEY(creation_ID),
            FOREIGN KEY(creation_creator) REFERENCES USER(username) ON UPDATE CASCADE ON DELETE CASCADE
        )
        """  
        create_table_query6 = """
        CREATE TABLE IF NOT EXISTS BIKE_PART(
            part_ID CHAR(20)  NOT NULL,
            brand VARCHAR(30) NOT NULL,
            type VARCHAR(30) NOT NULL,
            material VARCHAR(20) NOT NULL,
            size VARCHAR(10) NOT NULL,
            PRIMARY KEY(part_ID)
        )
        """
        create_table_query7 = """
        CREATE TABLE IF NOT EXISTS STEERING_PART(
            part_ID CHAR(20) UNIQUE NOT NULL,
            threaded VARCHAR(10) NOT NULL,
            PRIMARY KEY(part_ID),
            FOREIGN KEY(part_ID) REFERENCES BIKE_PART(part_ID) ON UPDATE CASCADE ON DELETE CASCADE
        )
        """
        create_table_query8 = """
        CREATE TABLE IF NOT EXISTS TIRE_PART(
            part_ID CHAR(20) UNIQUE NOT NULL,
            width VARCHAR(10) NOT NULL,
            tube_type VARCHAR(20) NOT NULL,
            PRIMARY KEY(part_ID),
            FOREIGN KEY(part_ID) REFERENCES BIKE_PART(part_ID) ON UPDATE CASCADE ON DELETE CASCADE
        )
        """
        create_table_query9 = """
        CREATE TABLE IF NOT EXISTS BIKE_CONTENTS(
            creation_ID CHAR(20)  NOT NULL,
            part_ID CHAR(20) NOT NULL,
            PRIMARY KEY(creation_ID, part_id),
            FOREIGN KEY(part_ID) REFERENCES BIKE_PART(part_ID) ON UPDATE CASCADE ON DELETE CASCADE,
            FOREIGN KEY(creation_ID) REFERENCES CREATION(creation_ID) ON UPDATE CASCADE ON DELETE CASCADE
        )
        """
        # You can use cursor to execute any SQL query: SELECT, INSERT, UPDATE, DELETE, or CREATE TABLE.
        # Note that cursor in Python MySQL libraries and “cursor” in MySQL itself are slightly different concepts.
        cursor.execute(create_table_query)
        print("Table 'Courses' created successfully")
        cursor.execute(create_table_query2)
        print("Table 'Groups' created successfully")
        cursor.execute(create_table_query3)
        print("Table 'Members' created successfully")
        cursor.execute(create_table_query4)
        print("Table 'Posts' created successfully")
        cursor.execute(create_table_query5)
        print("Table 'Creations' created successfully")
        cursor.execute(create_table_query6)
        print("Table 'Bike Parts' created successfully")
        cursor.execute(create_table_query7)
        print("Table 'Steering Parts' created successfully")
        cursor.execute(create_table_query8)
        print("Table 'Tire Parts' created successfully")
        cursor.execute(create_table_query9)
        print("Table 'Bike Contents' created successfully")
        
    except Error as e:
        print("Error:", e)
        
    finally:
        ## Terminate Connection
        cursor.close()
        connection.close()
        print("MySQL connection closed")

def insert_initial_data():
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )

        if connection.is_connected():
            print("Connected to MySQL")
            # In Python’s MySQL libraries (like mysql-connector-python), a cursor is essentially your tool for interacting with the database
            cursor = connection.cursor()
        
        ## Inserting Tables
    
        # Parameterized query
        insert_query = """
        INSERT INTO USER (username, bike_interest, exp_level, bike_discipline, privacy_setting)
        VALUES (%s, %s, %s, %s, %s)
        """
        insert_query2 = """
        INSERT INTO GROUP_X (group_id, group_creator, group_name, icon)
        VALUES (%s, %s, %s, %s)
        """
        insert_query3 = """
        INSERT INTO MEMBER_LIST (username, group_id)
        VALUES (%s, %s)
        """
        insert_query4 = """
        INSERT INTO POST (post_id, title, description, media_link, poster, group_id, searchtag_1, searchtag_2, searchtag_3)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        insert_query5 = """
        INSERT INTO CREATION(creation_id, creation_creator, name)
        VALUES (%s, %s, %s)
        """
        insert_query6 = """
        INSERT INTO BIKE_PART(part_ID, brand, type, material, size)
        VALUES (%s, %s, %s, %s, %s)
        """

        insert_query7 = """
        INSERT INTO STEERING_PART(part_ID, threaded)
        VALUES (%s, %s)
        """

        insert_query8 = """
        INSERT INTO TIRE_PART(part_ID, width, tube_type)
        VALUES (%s, %s, %s)
        """

        insert_query9 = """
        INSERT INTO BIKE_CONTENTS(creation_ID, part_ID)
        VALUES (%s, %s)
        """
        # List of records to insert
        records = [
            ('azvercova', 'urban', 'beginner', 'cycling', 'private'),
            ('srygula', 'downhill mountain biking', 'expert', 'mountain biking', 'public'),
            ('chusaby', 'enduro', 'intermediate', 'mountain biking', 'private'),
            ('djohns', 'urban', 'beginner', 'road cycling', 'private'),
            ('klewis', 'gravel', 'intermediate', 'gravel cycling', 'public'),
            ('hcolsman', 'urban', 'beginner', 'cycling', 'private'),
            ('mharris', 'cross country', 'expert', 'mountain biking', 'public'),
            ('kharris', 'adventure', 'intermediate', 'BMX', 'private'), 
            ('rbryan', 'urban', 'expert', 'cyclocross', 'private'), 
            ('lmitchell', 'gravel', 'intermediate', 'track cycling', 'public')
        ]
    
        records2 = [
            ('1', 'srygula', '', ''),
            ('2', 'azvercova', 'babby', 'https://images.pexels.com/photos/7135037/pexels-photo-7135037.jpeg'),
            ('34', 'mharris', 'team3', 'https://images.pexels.com/photos/30018100/pexels-photo-30018100.jpeg'),
            ('5678', 'hcolsman', 'cycling team', 'https://kajabi-storefronts-production.kajabi-cdn.com/kajabi-storefronts-production/file-uploads/blogs/2147496990/images/baf1a4-7df-5252-8c3e-b240a1f7af_AdobeStock_416790218.jpeg'),
            ('9786', 'rbryan', 'Bay Cyclists', 'https://content.r9cdn.net/rimg/dimg/69/1b/cca1e76b-city-13852-1633ad11236.jpg?width=1366&height=768&crop=true'),
            ('26', 'chusaby', 'Oregonians', 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSfLO53sIKg-xzgLcAMaVzEnyHWS6_Rn97dd2oniCDT-bNZd10Gkn6yNrjp&s=10'),
            ('1998023', 'lmitchell', 'gravel group', 'https://cdn.5280.com/2023/08/Marcus-action_Johsua-W.-Strong_20230720_JWS_5280Mag_GravelCycling_Marcus_300dpi_013.jpeg'),
            ('1267', 'djohns', 'gravel beginners', 'https://images.pexels.com/photos/4253058/pexels-photo-4253058.jpeg'),
            ('10', 'srygula', 'weekday riders', 'https://images.pexels.com/photos/10477175/pexels-photo-10477175.jpeg'),
            ('44', 'kharris', 'daredevils', 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT9_pahjmcXuGCPSoxBhAgYRBsSsw0wMQf7SAMEM3FDqydp4qzeXym-oLs&s=10')
        ]

        records3 = [
            ('azvercova', '2'),
            ('srygula', '1'),
            ('mharris', '34'),
            ('hcolsman', '5678'),
            ('rbryan', '9786'),
            ('chusaby', '26'),
            ('lmitchell', '1998023'),
            ('djohns', '1267'),
            ('kharris', '44'),
            ('srygula', '2')
        ]

        records4 = [
            ('252', 'Bike Trick', 'Here is my first bike trick!', 'https://kharrisvideo', 'kharris', '44', 'BMX', 'video', 'intermediate'),
            ('54', 'First Post', 'Hi', 'https://currentbike', 'azvercova', '2', 'tracking', 'beginner', 'first'),
            ('415', 'Upcoming ride', 'Members, here are the details for the next group ride. Hope to see you there!', '', 'djohns', '1267', 'gravel', 'team', 'bonding'),
            ('328', 'Help!', 'Does anyone have a spare helmet?', '', 'mharris', '34', 'helmet', 'team3', 'sharing'),
            ('12', 'Ride buddy', 'I just moved to oregon and am looking for bike buddy near Bend?', '', 'chusaby', '26', 'oregon', 'bike', 'newtoarea'),
            ('48', 'CycloCross Advice?', 'I have been struggling finding nice places to train, what spots are your favorite?', '', 'rbryan', '9786', 'cyclocross', 'SF', 'recs'),
            ('28', 'Best beginner bikes for cyclo?', 'I want to switch but do not know where to start', '', 'srygula', '1', 'help', 'ideas', 'switch'),
            ('3', 'My Bike Design', 'Look what I made', 'https://mybikedesign', 'lmitchell', '1998023', 'tires', 'steering', 'image'),
            ('17', 'Cycling Upgrades', 'What things can I add to improve my cycling setup?', 'https://currentbikelink', 'hcolsman', '5678', 'cycling', 'advice', 'hcolsman')
        ]

        records5 = [
            ('1', 'azvercova', 'myfirstcreation'),
            ('2', 'chusaby', 'bikedraft'),
            ('3', 'rbryan', 'myfirstcreation'),
            ('4', 'mharris', 'myfirstcreation'),
            ('5', 'kharris', 'BMX creation'),
            ('6', 'lmitchell', 'brainstorm'),
            ('7', 'djohns', 'bike'),
            ('8', 'srygula', 'dreambikes'),
            ('9', 'hcolsman', 'myfirstcreation'),
            ('10', 'klewis', 'favebike')
        ]

        records6 = [
            ('76556', 'Shimano', 'steering', 'leather', '29'),
            ('946044', 'SRAM', 'steering', 'carbon', '1'),
            ('13', 'Campagnolo', 'tire', 'carbon', '29'),
            ('83', 'Mirchoshift', 'tire', 'steel', '27.5'),
            ('106', 'TRP', 'steering', 'suede', '1'),
            ('225', 'Fox factory', 'steering', 'plastic', '1.25'),
            ('253', 'Race Face', 'tire', 'carbon', '26'),
            ('113', 'OneUp', 'tire', 'steel', '27'),
            ('63', 'RockShox', 'steering', 'rubber', '1.5'),
            ('7', 'PNW Components', 'steering', 'rubber', '1.125'),
            ('33', 'Shimano', 'steering', 'leather', '27'),
            ('34', 'SRAM', 'steering', 'carbon', '29'),
            ('943','Campagnolo','tire', 'carbon', '29'),
            ('2', 'Race Face', 'tire', 'carbon', '27.5'),
            ('290','OneUp', 'tire','steel', '27'),
            ('778','PNW Components', 'tire', 'rubber', '29'),
            ('122','Mirchoshift', 'tire', 'rubber', '26'),
            ('900478', 'Race Face', 'tire', 'steel', '26')
        ]

        records7 = [
            ('76556', 'yes'),
            ('946044', 'yes'),
            ('33', 'no'),
            ('34', 'no'),
            ('106', 'yes'),
            ('225', 'no'),
            ('253', 'no'),
            ('113', 'yes'),
            ('63', 'yes'),
            ('7', 'no')   
        ]

        records8 = [
            ('13','29', 'rubber'),
            ('83','27.5', 'latex'),
            ('253','26', 'TPU'),
            ('113','27', 'rubber'),
            ('943','29', 'rubber'),
            ('2','27.5', 'rubber'),
            ('290','27', 'latex'),
            ('778','29', 'TPU'),
            ('122','26', 'rubber'),
            ('900478','26', 'TPU')
        ]

        records9 = [
            ('1', '76556'),
            ('2', '943'),
            ('3', '13'),
            ('4', '83'),
            ('5', '106'),
            ('6', '225'),
            ('7', '113'),
            ('8', '63'),
            ('9', '7'),
            ('10', '253')
        ]
        
        # Insert multiple records at once
        cursor.executemany(insert_query, records)
        print("finished insert 1")        
        cursor.executemany(insert_query2, records2)
        print("finished insert 2")
        cursor.executemany(insert_query3, records3)
        print("finished insert 3")
        cursor.executemany(insert_query4, records4)
        print("finished insert 4")
        cursor.executemany(insert_query5, records5)
        print("finished insert 5")
        cursor.executemany(insert_query6, records6)
        print("finished insert 6")
        cursor.executemany(insert_query7, records7)
        print("finished insert 7")
        cursor.executemany(insert_query8, records8)
        print("finished insert 8")
        cursor.executemany(insert_query9, records9)
        print("finished insert 9")

        
        connection.commit()  # Save all changes

        print(f"{cursor.rowcount} records inserted successfully")
        
    except Error as e:
        print("Error:", e)
            
    finally:
        ## Terminate Connection
        cursor.close()
        connection.close()
        print("MySQL connection closed")

def getAllPartsAcrossCreations():
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )

        if connection.is_connected():
            print("Connected to MySQL")
            # In Python’s MySQL libraries (like mysql-connector-python), a cursor is essentially your tool for interacting with the database
            cursor = connection.cursor()

        ## Queries

        # Query 1
        print("All user creations & the parts used: ")
        select_all_creations_query = """ 
        SELECT 
            c.creation_ID,
            c.creation_creator,
            b.part_ID
            FROM CREATION as c
            JOIN BIKE_CONTENTS as b
            ON c.creation_ID = b.creation_ID;
        """
        cursor.execute(select_all_creations_query)
        rows = cursor.fetchall()

        print("Column headers: " , cursor.column_names)
        for row in rows:
            print(row)
        print("-" * 50)

    except Error as e:
        print("Error:", e)
            
    finally:
        ## Terminate Connection
        cursor.close()
        connection.close()
        print("MySQL connection closed")

def getUserCreatedGroupCount():
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )

        if connection.is_connected():
            print("Connected to MySQL")
            # In Python’s MySQL libraries (like mysql-connector-python), a cursor is essentially your tool for interacting with the database
            cursor = connection.cursor()
        
        # Query 2
        print("All Created Groups:")
        select_all_groups_query = "SELECT COUNT(*) AS CREATED_GROUP_COUNT FROM GROUP_X"
        cursor.execute(select_all_groups_query)
        # fetchall() is a method of the cursor in Python’s MySQL libraries 
        # that lets you retrieve all the rows returned by a SELECT query at once.
        rows = cursor.fetchall()
        
        # Print column headers
        print("Column headers:", cursor.column_names)
        for row in rows:
            print(row)
        print("-" * 50)

    except Error as e:
        print("Error:", e)
                
    finally:
        ## Terminate Connection
        cursor.close()
        connection.close()
        print("MySQL connection closed")
    
def get26InchTireIDs():
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )

        if connection.is_connected():
            print("Connected to MySQL")
            # In Python’s MySQL libraries (like mysql-connector-python), a cursor is essentially your tool for interacting with the database
            cursor = connection.cursor()
        
        # Query 3
        print("Number of Tires with 26 inch width along with their ids: ")
        
        select_where_bike_part_query = """
        SELECT part_ID, COUNT(*) AS TIRE_PART_COUNT
            FROM BIKE_PART 
            WHERE part_ID IN(
                SELECT part_ID
                FROM TIRE_PART 
                WHERE width = 26
            )
            GROUP BY part_ID;
        """
        cursor.execute(select_where_bike_part_query)
        rows = cursor.fetchall()
        
        # Print column headers
        print("Column headers:", cursor.column_names)
        for row in rows:
            print(row)
        print("-" * 50)
        
    except Error as e:
        print("Error:", e)
                
    finally:
        ## Terminate Connection
        cursor.close()
        connection.close()
        print("MySQL connection closed")
    
def getPopulatedGroups():
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )

        if connection.is_connected():
            print("Connected to MySQL")
            # In Python’s MySQL libraries (like mysql-connector-python), a cursor is essentially your tool for interacting with the database
            cursor = connection.cursor()

        # Query 4
        print("IDs of user groups with 2+ users: ")
        select_group_ids_query = """
        SELECT group_id 
            FROM MEMBER_LIST 
            GROUP BY group_id HAVING COUNT(*) >= 2; 
        """
        cursor.execute(select_group_ids_query)
        rows = cursor.fetchall()
        
        # Print column headers
        print("Column headers:", cursor.column_names)
        for row in rows:
            print(row)
        print("-" * 50)

    except Error as e:
        print("Error:", e)
                
    finally:
        ## Terminate Connection
        cursor.close()
        connection.close()
        print("MySQL connection closed")

def getUsersAndGroups():
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )

        if connection.is_connected():
            print("Connected to MySQL")
            # In Python’s MySQL libraries (like mysql-connector-python), a cursor is essentially your tool for interacting with the database
            cursor = connection.cursor()
        
        # Query 5
        print("Users and what groups they are a part of: ")
        select_all_user_group_info_query = """
        SELECT u.username, u.bike_interest, u.exp_level, m.group_ID 
            FROM USER as u 
            LEFT JOIN MEMBER_LIST as m  
            ON u.username = m.username;
        """
        cursor.execute(select_all_user_group_info_query)
        rows = cursor.fetchall()
        
        # Print column headers
        print("Column headers:", cursor.column_names)
        for row in rows:
            print(row)
        print("-" * 50)

        print("Finished SQL Queries")
        
    except Error as e:
        print("Error:", e)
            
    finally:
        ## Terminate Connection
        cursor.close()
        connection.close()
        print("MySQL connection closed")

def updatePart34ToThreaded():
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )

        if connection.is_connected():
            print("Connected to MySQL")
            # In Python’s MySQL libraries (like mysql-connector-python), a cursor is essentially your tool for interacting with the database
            cursor = connection.cursor()

        ## Write Operation (UPDATE)
        
        # UPDATE query: updates steering part 34 to threaded
        update_steering_part_query = """
        UPDATE STEERING_PART
            SET threaded = 'yes'
            WHERE part_ID = 34
        """
        data = ('34', 'yes')  # part id, new threaded classification

        cursor.execute(update_steering_part_query)
        connection.commit()  # save changes

        print(f"{cursor.rowcount} record(s) updated successfully")
    
    except Error as e:
        print("Error:", e)
            
    finally:
        ## Terminate Connection
        cursor.close()
        connection.close()
        print("MySQL connection closed")