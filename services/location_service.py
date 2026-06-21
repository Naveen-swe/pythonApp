from database.db import get_db
from config import PER_PAGE
import os

# zones
def get_zones():
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        f'''SELECT * FROM "TTS_ZONES"''',
    )
    zones = cur.fetchall()
    cur.close()
    conn.close()
    return zones

# Zone Management starts here
def get_zones_page(page: int, search: str):
    offset = (page - 1) * PER_PAGE

    conn = get_db()
    cur = conn.cursor()

    base_where = ""
    params_filter = []
    if search:
        base_where = ''' WHERE ("NAME" ILIKE %s OR "ZONE_CODE" ILIKE %s)'''
        like = f"%{search}%"
        params_filter = [like, like]

    cur.execute(
        f'SELECT COUNT(*) AS cnt FROM "TTS_ZONES" {base_where}',
        params_filter,
    )
    total = cur.fetchone()["cnt"]

    cur.execute(
        f'''SELECT * FROM "TTS_ZONES" 
            {base_where}
            ORDER BY "ZONE_CODE" NULLS LAST
            LIMIT %s OFFSET %s''',
        params_filter + [PER_PAGE, offset],
    )
    zones_list = cur.fetchall()
    cur.close()
    conn.close()

    return zones_list, total

# update zone details
def update_zone_in_db(zone_code, name, status):
    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute(
            f'''UPDATE "TTS_ZONES" SET "NAME" = %s, "STATUS" = %s
                WHERE "ZONE_CODE" = %s''',
            [name, status, zone_code],
        )
        conn.commit()
    except Exception as e:
        conn.rollback()
        print(f"Error updating zone: {e}")
        return False
    cur.close()
    conn.close()
    return True

# add zone details
def add_zone_in_db(zone_code, name, status):
    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute(
            f'''INSERT INTO "TTS_ZONES" ("ZONE_CODE", "NAME", "STATUS")
                VALUES (%s, %s, %s)''',
            [zone_code, name, status],
        )
        conn.commit()
    except Exception as e:
        conn.rollback()
        print(f"Error adding zone: {e}")
        return False
    cur.close()
    conn.close()
    return True


# District Management starts here
def get_districts_page(page: int, search: str):
    offset = (page - 1) * PER_PAGE

    conn = get_db()
    cur = conn.cursor()

    base_where = ''' WHERE d."STATE" = %s '''
    params_filter = [os.environ.get("STATE", "Himachal Pradesh")]
    if search:
        base_where += ''' AND (d."NAME" ILIKE %s OR d."DISTRICT_CODE" ILIKE %s)'''
        like = f"%{search}%"
        params_filter += [like, like]

    cur.execute(
        f'SELECT COUNT(*) AS cnt FROM "TTS_DISTRICT" d {base_where}',
        params_filter,
    )
    total = cur.fetchone()["cnt"]

    cur.execute(
        f'''SELECT  d.*,z."NAME" AS "ZONE_NAME" FROM "TTS_DISTRICT" d
            LEFT JOIN "TTS_ZONES" z
            ON z."ZONE_CODE" = d."ZONE_ID"
            {base_where}
            ORDER BY d."NAME" NULLS LAST
            LIMIT %s OFFSET %s''',
        params_filter + [PER_PAGE, offset],
    )
    districts_list = cur.fetchall()
    
    cur.close()
    conn.close()
    return districts_list, total


# fetch district by id
def get_district_byid(district_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        f'''SELECT * FROM "TTS_DISTRICT" WHERE "DISTRICT_CODE" = %s''',
        [district_id],
    )
    district = cur.fetchone()
    cur.close()
    conn.close()
    return district

# update district details
def update_district_in_db(district_id, name, zone_code, district_type, status):
    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute(
            f'''UPDATE "TTS_DISTRICT" SET "NAME" = %s, "ZONE_ID" = %s, "DISTRICT_TYPE" = %s, "STATUS" = %s
                WHERE "DISTRICT_CODE" = %s''',
            [name, zone_code, district_type, status, district_id],
        )
        conn.commit()
    except Exception as e:
        conn.rollback()
        print(f"Error updating district: {e}")
        return False
    cur.close()
    conn.close()
    return True
    

# Circle Management starts here
def get_circles_page(page: int, search: str):
    offset = (page - 1) * PER_PAGE

    conn = get_db()
    cur = conn.cursor()

    params_filter = []
    base_where = ""
    if search:
        base_where = ''' WHERE (c."CIRCLE_NAME" ILIKE %s OR c."CIRCLE_CODE" ILIKE %s)'''
        like = f"%{search}%"
        params_filter += [like, like]

    cur.execute(
        f'SELECT COUNT(*) AS cnt FROM "TTS_CIRCLES" c {base_where}',
        params_filter,
    )
    total = cur.fetchone()["cnt"]

    cur.execute(
        f'''SELECT c.*, d."NAME" AS "DISTRICT_NAME" FROM "TTS_CIRCLES" c
            LEFT JOIN "TTS_DISTRICT" d
            ON d."DISTRICT_CODE" = c."DISTRICT_ID"
            {base_where}
            ORDER BY c."CIRCLE_NAME" NULLS LAST
            LIMIT %s OFFSET %s''',
        params_filter + [PER_PAGE, offset],
    )
    circles_list = cur.fetchall()

    cur.execute(
        f'''SELECT * FROM "TTS_DISTRICT" WHERE "STATE" = %s''',
        [os.environ.get("STATE", "Himachal Pradesh")]
    )
    districts = cur.fetchall()

    cur.close()
    conn.close()
    return circles_list, districts, total

# add circle details
def add_circle_in_db(district_code, circle_id, circle_name):
    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute(
            f'''INSERT INTO "TTS_CIRCLES" ("CIRCLE_CODE", "DISTRICT_ID", "CIRCLE_NAME")
                VALUES (%s, %s, %s)''',
            [circle_id, district_code, circle_name],
        )
        conn.commit()
    except Exception as e:
        conn.rollback()
        print(f"Error adding circle: {e}")
        return False
    cur.close()
    conn.close()
    return True

# Location Management starts here
def get_locations_page(page: int, search: str):
    offset = (page - 1) * PER_PAGE

    conn = get_db()
    cur = conn.cursor()

    base_where = ""
    params_filter = []
    if search:
        base_where += ''' WHERE (l."NAME" ILIKE %s OR l."DISTRICT_ID" ILIKE %s)'''
        like = f"%{search}%"
        params_filter += [like, like]

    cur.execute(
        f'SELECT COUNT(*) AS cnt FROM "TTS_LOCATION" l {base_where}',
        params_filter,
    )
    total = cur.fetchone()["cnt"]

    cur.execute(
        f'''SELECT l.*, d."NAME" AS "DISTRICT_NAME", lt."NAME" AS "LOCATION_TYPE_NAME" FROM "TTS_LOCATION" l
            LEFT JOIN "TTS_DISTRICT" d
            ON d."DISTRICT_CODE" = l."DISTRICT_ID"
            LEFT JOIN "TTS_LOCATION_TYPE" lt
            ON lt."ID" = l."LOCATION_TYPE_ID"
            {base_where}
            ORDER BY l."LOCATION_CODE"::int NULLS LAST
            LIMIT %s OFFSET %s''',
        params_filter + [PER_PAGE, offset],
    )
    locations_list = cur.fetchall()
    
    cur.close()
    conn.close()
    return locations_list, total

def update_location_status_in_db(location_code, status):
    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute(
            f'''UPDATE "TTS_LOCATION" SET "STATUS" = %s
                WHERE "LOCATION_CODE" = %s''',
            [status, location_code],
        )
        conn.commit()
    except Exception as e:
        conn.rollback()
        print(f"Error updating location status: {e}")
        return False
    cur.close()
    conn.close()
    return True

def get_location_by_code(id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        f''' SELECT l.*, tl."NAME" as "LOCATION_TYPE_NAME",d."NAME" AS "DISTRICT_NAME" FROM "TTS_LOCATION" l
        LEFT JOIN "TTS_LOCATION_TYPE" tl on tl."ID" = l."LOCATION_TYPE_ID"
        LEFT JOIN "TTS_DISTRICT" d on d."DISTRICT_CODE" = l."DISTRICT_ID"
        WHERE l."LOCATION_CODE" = %s''',
        [id],
    )
    location = cur.fetchone()
    cur.close()
    conn.close()
    return location

def update_location_in_db(data):
    location_id = data.get("location_id")
    location_type = data.get("location_type")
    location_name = data.get("location_name")
    address1 = data.get("address1")
    address2 = data.get("address2")
    pin = data.get("pin")
    city = data.get("city")
    district = data.get("district")
    phone = data.get("phone")
    try:

        conn = get_db()
        cur = conn.cursor()

        cur.execute(
            ''' UPDATE "TTS_LOCATION" SET "LOCATION_TYPE_ID" = %s, "NAME" = %s, "ADDRESS1" = %s, "ADDRESS2" = %s, "PIN_CODE" = %s, "CITY" = %s, "DISTRICT_ID" = %s, "PHONE_NUMBER" = %s
            WHERE "ID" = %s''',
            [location_type, location_name, address1, address2, pin, city, district, phone, location_id],
        )
        conn.commit()
    except Exception as e:
        conn.rollback()
        print(f"Error updating location: {e}")
        return False
    cur.close()
    conn.close()
    return True

#Location Type Managment starts here
def get_locationtypes_page(page: int, search: str):
    offset = (page - 1) * PER_PAGE

    conn = get_db()
    cur = conn.cursor()

    base_where = ""
    params_filter = []
    if search:
        base_where += ''' WHERE ("ID" ILIKE %s OR "NAME" ILIKE %s)'''
        like = f"%{search}%"
        params_filter += [like, like]

    cur.execute(
        f'SELECT COUNT(*) AS cnt FROM "TTS_LOCATION_TYPE" l {base_where}',
        params_filter,
    )
    total = cur.fetchone()["cnt"]

    cur.execute(
        f'''SELECT * FROM "TTS_LOCATION_TYPE"
            {base_where}
            ORDER BY "ID"::int NULLS LAST
            LIMIT %s OFFSET %s''',
        params_filter + [PER_PAGE, offset],
    )
    locations_list = cur.fetchall()
    
    cur.close()
    conn.close()
    return locations_list, total
