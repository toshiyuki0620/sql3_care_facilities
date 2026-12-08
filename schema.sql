CREATE TABLE care_facilities_new (
    muni_code TEXT,          -- 都道府県コード又は市区町村コード
    no TEXT,                 -- NO（※システム内の固有の番号、例: A0000034601）
    desig_org TEXT,          -- 指定機関名
    corp_name TEXT,          -- 法人の名称
    corp_name_kana TEXT,     -- 法人の名称_かな
    corp_no TEXT,            -- 法人番号
    corp_city TEXT,          -- 法人住所（市区町村）
    corp_addr TEXT,          -- 法人住所（番地以降）
    corp_tel TEXT,           -- 法人電話番号
    corp_fax TEXT,           -- 法人FAX番号
    corp_url TEXT,           -- 法人URL
    service_type TEXT,       -- サービス種別
    office_name TEXT,        -- 事業所の名称
    office_name_kana TEXT,   -- 事業所の名称_かな
    office_no TEXT,          -- 事業所番号
    office_city TEXT,        -- 事業所住所（市区町村）
    office_addr TEXT,        -- 事業所住所（番地以降）
    office_tel TEXT,         -- 事業所電話番号
    office_fax TEXT,         -- 事業所FAX番号
    office_url TEXT,         -- 事業所URL
    lat REAL,                -- 事業所緯度
    lng REAL,                -- 事業所経度
    hours_weekday TEXT,      -- 利用可能な時間帯（平日）
    hours_sat TEXT,          -- 利用可能な時間帯（土曜）
    hours_sun TEXT,          -- 利用可能な時間帯（日曜）
    hours_holiday TEXT,      -- 利用可能な時間帯（祝日）
    closed_days TEXT,        -- 定休日
    hours_note TEXT,         -- 利用可能曜日特記事項（留意事項）
    capacity INTEGER,         -- 定員
    PRIMARY KEY (no, service_type ,office_no)
);

