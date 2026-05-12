from flask import Flask, render_template, request, jsonify
import psycopg2

app = Flask(__name__)

def get_conn():
    return psycopg2.connect(
        dbname="e-drug",
        user="postgres",
        password="Yanis2003",
        host="localhost",
        port="5432"
    )

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/search")
def search():
    q = request.args.get("q", "")

    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    SELECT 
        id, name, class, route, target,
        cmaximum, tmax, vd, ppb, cl, ht, solubility
    FROM drug
    WHERE 
        CAST(id AS TEXT) ILIKE %s
        OR name ILIKE %s
        OR inn ILIKE %s
    ORDER BY name
    LIMIT 20;
""", (f"%{q}%", f"%{q}%", f"%{q}%"))

    rows = cur.fetchall()
    cur.close()
    conn.close()

    results = []
    for r in rows:
        results.append({
            "id": r[0],
            "name": r[1],
            "class": r[2],
            "route": r[3],
            "target": r[4],
            "cmax": r[5],
            "tmax": r[6],
            "vd": r[7],
            "ppb": r[8],
            "cl": r[9],
            "half_life": r[10],
            "solubility": r[11],
            "image_url": f"https://chemoinfo.ipmc.cnrs.fr/TMP/tmp.59729/img_{r[0]}_mol.png"
        })

    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True)