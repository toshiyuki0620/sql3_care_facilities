import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, request, render_template

app = Flask(__name__)

# DB接続設定
DATABASE_PATH = Path(__file__).with_name("care_facilities.db")


def dict_row(cursor, row):
    return {column[0]: row[index] for index, column in enumerate(cursor.description)}

# カラム名と日本語ラベルの対応表
LABELS = {
    "muni_code": "都道府県/市区町村コード",
    "no": "NO（固有番号）",
    "desig_org": "指定機関名",
    "corp_name": "法人の名称",
    "corp_name_kana": "法人の名称（かな）",
    "corp_no": "法人番号",
    "corp_city": "法人住所（市区町村）",
    "corp_addr": "法人住所（番地以降）",
    "corp_tel": "法人電話番号",
    "corp_fax": "法人FAX番号",
    "corp_url": "法人URL",
    "service_type": "サービス種別",
    "office_name": "事業所の名称",
    "office_name_kana": "事業所の名称（かな）",
    "office_no": "事業所番号",
    "office_city": "事業所住所（市区町村）",
    "office_addr": "事業所住所（番地以降）",
    "office_tel": "事業所電話番号",
    "office_fax": "事業所FAX番号",
    "office_url": "事業所URL",
    "lat": "事業所緯度",
    "lng": "事業所経度",
    "hours_weekday": "利用可能な時間帯（平日）",
    "hours_sat": "利用可能な時間帯（土曜）",
    "hours_sun": "利用可能な時間帯（日曜）",
    "hours_holiday": "利用可能な時間帯（祝日）",
    "closed_days": "定休日",
    "hours_note": "利用可能曜日特記事項",
    "capacity": "定員",
}

@app.route("/")
def index():
    mode = request.args.get("mode", "list")
    city = request.args.get("city", "").strip()
    corp_kana = request.args.get("corp_kana", "").strip()
    kana = request.args.get("kana", "").strip()
    service = request.args.get("service", "").strip()
    
    page = max(1, request.args.get("page", 1, type=int))
    list_page = max(1, request.args.get("list_page", 1, type=int))
    per_page = 50  # 一覧画面の1ページあたりの表示件数

    conditions = []
    params = []

    if city:
        conditions.append("office_city LIKE ?")
        params.append(f"%{city}%")
    if corp_kana:
        conditions.append("corp_name_kana LIKE ?")
        params.append(f"%{corp_kana}%")
    if kana:
        conditions.append("office_name_kana LIKE ?")
        params.append(f"%{kana}%")
    if service:
        conditions.append("service_type = ?")
        params.append(service)

    where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""
    # order_clause = "ORDER BY no, corp_no, service_type, office_no"
    order_clause = "ORDER BY  service_type, office_no, corp_no"
    

    with closing(sqlite3.connect(DATABASE_PATH)) as conn:
        conn.row_factory = dict_row
        with closing(conn.cursor()) as cur:
            # 1. サービス種別マスタ取得
            cur.execute("SELECT type_no, service_type FROM service ORDER BY type_no")
            service_list = cur.fetchall()

            # 2. 総件数取得
            cur.execute(
                f"SELECT COUNT(*) AS cnt FROM care_facilities_new {where_clause}",
                params,
            )
            total = cur.fetchone()["cnt"]

            record = None
            records = []
            max_list_page = max(1, (total + per_page - 1) // per_page)
            start_idx = 0
            end_idx = 0

            if total > 0:
                if mode == "detail":
                    # 詳細表示用（1件取得）
                    page = min(page, total)
                    offset = page - 1
                    query = (
                        f"SELECT * FROM care_facilities_new {where_clause} "
                        f"{order_clause} LIMIT 1 OFFSET ?"
                    )
                    cur.execute(query, params + [offset])
                    record = cur.fetchone()
                else:
                    # 一覧表示用（per_page件取得）
                    list_page = min(list_page, max_list_page)
                    offset = (list_page - 1) * per_page
                    query = f"""
                        SELECT no, service_type, office_name, corp_name, office_city
                        FROM care_facilities_new
                        {where_clause}
                        {order_clause}
                        LIMIT ? OFFSET ?
                    """
                    cur.execute(query, params + [per_page, offset])
                    records = cur.fetchall()
                    start_idx = offset + 1
                    end_idx = offset + len(records)

    return render_template(
        "index.html",
        mode=mode,
        record=record,
        records=records,
        total=total,
        page=page,
        list_page=list_page,
        max_list_page=max_list_page,
        per_page=per_page,
        start_idx=start_idx,
        end_idx=end_idx,
        city=city,
        corp_kana=corp_kana,
        kana=kana,
        service=service,
        service_list=service_list,
        labels=LABELS,
        proto="https:" + "//",
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

