from flask import render_template, request, redirect, url_for

def init_app(app): 
    projectlist = [{"Tarefa":"Identidade Visual", "Data":"05/09", "Categoria":"Design Gráfico"}]
    @app.route("/")
    def home():
        return render_template("index.html")


    @app.route("/projetos", methods=["GET", "POST"])
    def projetos():
        tarefa = "Identidade Visual"
        data = "05/09"
        category = "Design Gráfico"
        console = {"Categorias" : "Design Gráfico, " "Ux Design, " "Front-End" , "Serviços" : "Identidade Visual, " "Social Media, " "Design de Interface"}
        
       
        return render_template("projetos.html", tarefa=tarefa, data=data, category=category, console=console)
    
    
    @app.route("/newtarefa", methods=["GET", "POST"])
    def newtarefa():
        if request.method == "POST":
            if request.form.get("tarefa") and request.form.get("data") and request.form.category("category"):
                projectlist.append({"Tarefa": request.form.get("tarefa"), "Ano": request.form.get("data"), "Categoria": request.form.get("category")})
                return redirect(url_for("newtarefa"))
                
        return render_template("newtarefa.html", projectlist=projectlist)
    
    
    