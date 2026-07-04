from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Informasi Kampus</title>

        <style>

            body{
                margin:0;
                font-family:Arial, Helvetica, sans-serif;
                background:#eef5ff;
            }

            .header{
                background:#004aad;
                color:white;
                padding:20px;
                text-align:center;
            }

            .container{
                width:80%;
                margin:auto;
                margin-top:30px;
            }

            .card{
                background:white;
                border-radius:10px;
                padding:20px;
                margin-bottom:20px;
                box-shadow:0px 2px 10px rgba(0,0,0,0.2);
            }

            h2{
                color:#004aad;
            }

            ul{
                line-height:30px;
            }

            footer{
                text-align:center;
                color:#555;
                margin-top:30px;
                margin-bottom:20px;
            }

        </style>

    </head>

    <body>

        <div class="header">
            <h1>Website Informasi Kampus</h1>
            <p>Tugas Docker Compose - Cloud Computing</p>
        </div>

        <div class="container">

            <div class="card">

                <h2>Data Mahasiswa</h2>

                <p><b>Nama :</b> Agiel Munawar</p>

                <p><b>NPM :</b> 2410010539</p>

                <p><b>Program Studi :</b> Teknik Informatika</p>

            </div>

            <div class="card">

                <h2>Mata Kuliah Semester Ini</h2>

                <ul>

                    <li>Cloud Computing</li>

                    <li>Pemrograman Web</li>

                    <li>Pemrograman Berorientasi Objek</li>

                    <li>Data Mining</li>

                    <li>Basis Data</li>

                </ul>

            </div>

            <div class="card">

                <h2>Tujuan Pembelajaran</h2>

                <p>
                Aplikasi ini dibuat sebagai contoh implementasi
                Docker Compose menggunakan framework Flask
                pada mata kuliah Cloud Computing.
                </p>

            </div>

        </div>

        <footer>

            © 2026 Cloud Computing

        </footer>

    </body>

    </html>

    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)