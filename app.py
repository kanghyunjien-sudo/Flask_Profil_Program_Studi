from flask import Flask,render_template
app=Flask(__name__)
dosen=[{'nama':'Dr. Andi','matkul':'Algoritma','email':'andi@kampus.ac.id'},{'nama':'Dr. Budi','matkul':'Basis Data','email':'budi@kampus.ac.id'},{'nama':'Dr. Citra','matkul':'Jaringan','email':'citra@kampus.ac.id'}]
mahasiswa=[{'nama':'Ria','nim':'24210034','status':'Aktif'},{'nama':'Cello','nim':'24210015','status':'Aktif'},{'nama':'Rahmah','nim':'24210042','status':'Cuti'},{'nama':'Nuri','nim':'24210017','status':'Aktif'},{'nama':'Fate','nim':'24210036','status':'Aktif'},{'nama':'Dara','nim':'24210027','status':'Cuti'},{'nama':'David','nim':'24210019','status':'Aktif'},{'nama':'Lala','nim':'24210039','status':'Aktif'},{'nama':'Devan','nim':'24210040','status':'Lulus'},{'nama':'Rany','nim':'24210012','status':'Aktif'}]
@app.route('/')
def h(): return render_template('home.html',title='Home')
@app.route('/profil')
def p(): return render_template('profil.html',title='Profil')
@app.route('/dosen')
def d(): return render_template('dosen.html',title='Dosen',dosen=dosen)
@app.route('/mahasiswa')
def m(): return render_template('mahasiswa.html',title='Mahasiswa',mahasiswa=mahasiswa)
if __name__=='__main__': app.run(debug=True)
