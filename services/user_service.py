from database.db import get_db
from config import PER_PAGE
import os

# Fetch User Details
def get_users_page(page: int, search: str):
    offset = (page - 1) * PER_PAGE

    conn = get_db()
    cur = conn.cursor()

    base_where = '''WHERE u."STATUS" IN ('A','IA')'''
    params_filter = []
    if search:
        base_where += ''' AND (u."ID" ILIKE %s OR u."FIRST_NAME" ILIKE %s OR u."LAST_NAME" ILIKE %s OR u."EMAIL_ID" ILIKE %s)'''
        like = f"%{search}%"
        params_filter = [like, like, like, like]

    cur.execute(
        f'SELECT COUNT(*) AS cnt FROM "TTS_USER" u {base_where}',
        params_filter,
    )
    total = cur.fetchone()["cnt"]

    cur.execute(
        f'''SELECT u."ID", u."FIRST_NAME", u."MIDDLE_NAME", u."LAST_NAME",
                   u."EMAIL_ID", u."MOBILE_NUMBER", u."STATUS", u."LOC_TYPE",
                   u."CREATED_ON", r."NAME" AS role_name
            FROM "TTS_USER" u
            LEFT JOIN "TTS_USER_ROLE_MAP" m ON m."USER_ID" = u."ID"
            LEFT JOIN "TTS_ROLE" r ON r."ID" = m."ROLE_ID"
            {base_where}
            ORDER BY u."CREATED_ON" DESC NULLS LAST
            LIMIT %s OFFSET %s''',
        params_filter + [PER_PAGE, offset],
    )
    user_list = cur.fetchall()
    cur.close()
    conn.close()

    return user_list, total