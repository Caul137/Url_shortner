from flask import Flask, render_template, request, redirect, abort
from db import insert_url, init_db, get_orignal_url, get_all_urls, delete_url, get_last_created_url

init_db()
domain = "http://localhost:5000/"

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)

@app.route("/", methods=["GET"])
def home():
    all_urls = get_all_urls()
    
    last_url = get_last_created_url()
   
    url_completa  = ""

    if last_url:
        url_completa = f"http://localhost:5000/{last_url['id']}"



    return render_template("index.html", urls=all_urls, last_url=url_completa)


@app.route("/shorten", methods=["POST"])
def shorten():
    url = request.form.get("url")
    insert_url(url)

    return redirect('/')

@app.route("/<shorted_code>")
def redirect_to_original(shorted_code):
    original_url = get_orignal_url(shorted_code)
    if original_url:
    
        if not original_url.startswith(("http://", "https://")):
            original_url = "https://" + original_url
            
        return redirect(original_url)
    else:
    
        return abort(404)
    
@app.route("/delete/<shorted_code>", methods=["POST"])
def delete(shorted_code):
    delete_url(shorted_code)
    return redirect("/")



if __name__ == "__main__":
    app.run(debug=True)
