from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "movil"


# INICIO
@app.route("/")
def index():
    return render_template("index.html")


# REGLAS
@app.route("/reglas", methods=["GET", "POST"])
def reglas():

    mensaje = ""

    if request.method == "POST":

        r1 = request.form.get("r1")
        r2 = request.form.get("r2")
        check = request.form.get("check")

        if r1 == "" or r2 == "":
            mensaje = "Debes responder todo"

        elif (
            "compañeros" in r1.lower()
            and "profesor" in r1.lower()
            and "materia" in r1.lower()
            and "no" in r2.lower()
        ):

            if check:
                session["reglas"] = True
                return redirect(url_for("notas"))

            else:
                mensaje = "Debes aceptar el compromiso"

        else:
            mensaje = "Respuestas incorrectas"

    return render_template("reglas.html", mensaje=mensaje)


# NOTAS
@app.route("/notas", methods=["GET", "POST"])
def notas():

    if not session.get("reglas"):
        return redirect(url_for("reglas"))

    mensaje = ""

    if request.method == "POST":

        r1 = request.form.get("r1")
        r2 = request.form.get("r2")
        check = request.form.get("check")

        if r1 == "" or r2 == "":
            mensaje = "Debes responder todo"

        elif (
            (
                r1 == "40%"
                or r1 == "40"
                or r1.lower() == "cuarenta"
                or r1 == "40 %"
            )
            
            and
            
            (
                r2 == "50%"
                or r2 == "50"
                or r2.lower() == "cincuenta"
                or r2 == "50 %"
            )
            
        ):

            if check:
                session["notas"] = True
                return redirect(url_for("skills"))

            else:
                mensaje = "Debes aceptar el compromiso"

        else:
            mensaje = "Respuestas incorrectas"

    return render_template("notas.html", mensaje=mensaje)



# SKILLS
@app.route("/skills", methods=["GET", "POST"])
def skills():

    if not session.get("notas"):
        return redirect(url_for("notas"))

    mensaje = ""

    if request.method == "POST":

        r1 = request.form.get("r1")
        r2 = request.form.get("r2")
        check = request.form.get("check")

        if r1 == "" or r2 == "":
            mensaje = "Debes responder todo"

        elif (
            (
                "aplicaciones moviles" in r1.lower()
                or "aplicaciones móviles" in r1.lower()
            )
            
            and ("funcionales" in r2.lower())
        ):

            if check:
                session["skills"] = True
                return redirect(url_for("timeline"))

            else:
                mensaje = "Debes aceptar el compromiso"

        else:
            mensaje = "Respuestas incorrectas"

    return render_template("skills.html", mensaje=mensaje)


# TIMELINE
@app.route("/timeline", methods=["GET", "POST"])
def timeline():

    if not session.get("skills"):
        return redirect(url_for("skills"))

    mensaje = ""

    if request.method == "POST":

        r1 = request.form.get("r1")
        r2 = request.form.get("r2")
        check = request.form.get("check")

        if r1 == "" or r2 == "":
            mensaje = "Debes responder todo"

        elif (

            (
                r1 == "06-07-2026"
                or r1 == "6-7-2026"
                or r1 == "06-07-26"
                or r1 == "6-7-26"
                or r1 == "06/07/2026"
                or r1 == "6/7/2026"
                or r1.lower() == "6 de julio de 2026"
            )

            and

            (
                r2 == "17-08-2026"
                or r2 == "17-8-2026"
                or r2 == "17-08-26"
                or r2 == "17-08-26"
                or r2 == "17-8-26"
                or r2 == "17/08/2026"
                or r2 == "17/8/26"
                or r2.lower() == "17 de agosto de 2026"
            )

        ):

            if check:
                mensaje = "🎉 ¡Has sobrevivido Programación Móvil!"
            else:
                mensaje = "Debes aceptar el compromiso"

        else:
            mensaje = "Respuestas incorrectas"

    return render_template("timeline.html", mensaje=mensaje)


# REINICIAR PROGRESO
@app.route("/reiniciar")
def reiniciar():

    session.clear()

    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)