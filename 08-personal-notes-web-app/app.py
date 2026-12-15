
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from database import (
    initialize_database,
    get_all_notes,
    get_note,
    create_note,
    update_note,
    delete_note
)

app = Flask(__name__)
app.config["SECRET_KEY"] = "dev-only-change-this-key"

initialize_database()


@app.route("/")
def index():
    notes = get_all_notes()
    return render_template("index.html", notes=notes)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            flash("Title and content are required.")
            return render_template("add_note.html")

        create_note(title, content)

        flash("Note successfully added.")
        return redirect(url_for("index"))

    return render_template("add_note.html")


@app.route("/edit/<int:note_id>", methods=["GET", "POST"])
def edit(note_id):
    note = get_note(note_id)

    if note is None:
        return "Note not found", 404

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            flash("Title and content are required.")
            return render_template("edit_note.html", note=note)

        update_note(note_id, title, content)

        flash("Note successfully updated.")
        return redirect(url_for("index"))

    return render_template("edit_note.html", note=note)


@app.route("/delete/<int:note_id>", methods=["POST"])
def delete(note_id):
    note = get_note(note_id)

    if note is None:
        return "Note not found", 404

    delete_note(note_id)

    flash("Note successfully deleted.")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
