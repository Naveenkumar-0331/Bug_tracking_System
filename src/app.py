from flask import Flask, request, jsonify

app = Flask(__name__)
issues = []

@app.route("/")
def home():
    return "SCM Bug Tracking System Running"

@app.route("/issues", methods=["POST"])
def create_issue():
    data = request.json
    issue = {
        "id": len(issues) + 1,
        "title": data.get("title"),
        "status": "open"
    }
    issues.append(issue)
    return jsonify(issue), 201

@app.route("/issues", methods=["GET"])
def get_issues():
    return jsonify(issues)

@app.route("/issues/<int:id>", methods=["PUT"])
def close_issue(id):
    for issue in issues:
        if issue["id"] == id:
            issue["status"] = "closed"
            return jsonify(issue)
    return {"error": "Not found"}, 404

if __name__ == "__main__":
    app.run(debug=True)