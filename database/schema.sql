-- TTS_USER: stores user account information
CREATE TABLE IF NOT EXISTS public."TTS_USER" (
    "ID"            VARCHAR(50)  PRIMARY KEY,
    "FIRST_NAME"    VARCHAR(100),
    "MIDDLE_NAME"   VARCHAR(100),
    "LAST_NAME"     VARCHAR(100),
    "EMAIL_ID"      VARCHAR(200),
    "MOBILE_NUMBER" VARCHAR(20),
    "PASSWORD"      VARCHAR(64)  NOT NULL,
    "IS_ACTIVE"     CHAR(1)      DEFAULT 'Y',
    "STATUS"        CHAR(2)      DEFAULT 'A',
    "LOC_ID"        VARCHAR(20),
    "LOC_TYPE"      VARCHAR(50),
    "CREATED_ON"    TIMESTAMP    DEFAULT NOW()
);

-- TTS_ROLE: defines roles in the system
CREATE TABLE IF NOT EXISTS public."TTS_ROLE" (
    "ID"    SERIAL       PRIMARY KEY,
    "NAME"  VARCHAR(100) NOT NULL UNIQUE
);

-- TTS_USER_ROLE_MAP: maps users to roles
CREATE TABLE IF NOT EXISTS public."TTS_USER_ROLE_MAP" (
    "USER_ID" VARCHAR(50) REFERENCES public."TTS_USER"("ID"),
    "ROLE_ID" INTEGER     REFERENCES public."TTS_ROLE"("ID"),
    PRIMARY KEY ("USER_ID", "ROLE_ID")
);
