def fetch_user_with_role(cur, user_id: str):
    cur.execute(
        '''SELECT u."ID", u."FIRST_NAME", u."MIDDLE_NAME", u."LAST_NAME",
                  u."EMAIL_ID", u."MOBILE_NUMBER", u."STATUS", u."IS_ACTIVE",
                  u."LOC_TYPE", u."CREATED_ON",
                  r."NAME" AS role_name
           FROM public."TTS_USER" u
           LEFT JOIN public."TTS_USER_ROLE_MAP" m ON m."USER_ID" = u."ID"
           LEFT JOIN public."TTS_ROLE" r ON r."ID" = m."ROLE_ID"
           WHERE u."ID" = %s
           LIMIT 1''',
        (user_id,),
    )
    return cur.fetchone()
