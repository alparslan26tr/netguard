import sqlite3
import datetime
import csv
import io
from flask import Flask, request, jsonify, render_template, Response

app = Flask(__name__)


def veritabani_kur():
    with sqlite3.connect('veriler.db') as baglanti:
        imlec = baglanti.cursor()
        
        # Rapor
        imlec.execute('''
            CREATE TABLE IF NOT EXISTS raporlar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                zaman TEXT,
                cpu REAL,
                ram REAL
            )
        ''')
        
        # alarm
        imlec.execute('''
            CREATE TABLE IF NOT EXISTS alarmlar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                zaman TEXT,
                mesaj TEXT,
                tip TEXT
            )
        ''')
        

veritabani_kur()

# sayfa

@app.route('/')
def ana_sayfa():
    return render_template('dashboard.html')

@app.route('/rapor-et', methods=['POST'])
def rapor_karsila():
    gelen_veri = request.json
    cpu = float(gelen_veri['cpu']) 
    ram = float(gelen_veri['ram'])
    zaman = datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    with sqlite3.connect('veriler.db') as baglanti:
        imlec = baglanti.cursor()
        
        # veri kaydi
        imlec.execute("INSERT INTO raporlar (zaman, cpu, ram) VALUES (?, ?, ?)", (zaman, cpu, ram))
        
        # temizlik
        imlec.execute("DELETE FROM raporlar WHERE id NOT IN (SELECT id FROM raporlar ORDER BY id DESC LIMIT 500)")
        
        # analiz
        if cpu > 30:
            alarm_mesaji = f"Yüksek İşlemci Kullanımı Tespit Edildi! (CPU: %{cpu})"
            print(f"⚠️  ALARM: {alarm_mesaji}") 
            imlec.execute("INSERT INTO alarmlar (zaman, mesaj, tip) VALUES (?, ?, ?)", (zaman, alarm_mesaji, "Critical"))
    
    return jsonify({"mesaj": "İşlendi"}), 200

# veri
@app.route('/veriler', methods=['GET'])
def veri_ver():
    with sqlite3.connect('veriler.db') as baglanti:
        imlec = baglanti.cursor()
        imlec.execute("SELECT zaman, cpu, ram FROM raporlar ORDER BY id DESC LIMIT 50")
        veriler = imlec.fetchall()
    
    formatli_veri = []
    for satir in reversed(veriler):
        formatli_veri.append({"zaman": satir[0], "cpu": satir[1], "ram": satir[2]})
    return jsonify(formatli_veri)

# kapi
@app.route('/alarmlar', methods=['GET'])
def alarmlari_ver():
    with sqlite3.connect('veriler.db') as baglanti:
        imlec = baglanti.cursor()
        
        imlec.execute("SELECT zaman, mesaj, tip FROM alarmlar ORDER BY id DESC LIMIT 10")
        alarmlar = imlec.fetchall()
    
    formatli_alarmlar = []
    for satir in alarmlar:
        formatli_alarmlar.append({"zaman": satir[0], "mesaj": satir[1], "tip": satir[2]})
    return jsonify(formatli_alarmlar)

# indir
@app.route('/indir/csv')
def csv_indir():
    with sqlite3.connect('veriler.db') as baglanti:
        imlec = baglanti.cursor()
        # Tüm verileri çek
        imlec.execute("SELECT zaman, cpu, ram FROM raporlar ORDER BY id DESC")
        veriler = imlec.fetchall()

   
    cikti = io.StringIO()
    yazici = csv.writer(cikti)
    yazici.writerow(['Zaman', 'CPU (%)', 'RAM (%)']) 
    yazici.writerows(veriler) 

    return Response(
        cikti.getvalue(),
        mimetype="text/csv",
        headers={"Content-disposition": "attachment; filename=sistem_raporu.csv"}
    )

if __name__ == '__main__':
    app.run(debug=True, port=5000)