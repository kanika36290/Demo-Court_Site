from flask import Flask, render_template, request
from scraper import fetch_case_data
from models import Session, QueryLog

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        case_type = request.form["case_type"]
        case_number = request.form["case_number"]
        filing_year = request.form["filing_year"]

        try:
            data = fetch_case_data(case_type, case_number, filing_year)

            # Log to database
            session = Session()
            log = QueryLog(
                case_type=case_type,
                case_number=case_number,
                filing_year=filing_year,
                raw_response=str(data)
            )
            session.add(log)
            session.commit()
            session.close()

            return render_template("result.html", data=data)
        except Exception as e:
            return f"Error fetching data: {e}"

    return render_template("form.html")

if __name__ == "__main__":
    app.run(debug=True)
