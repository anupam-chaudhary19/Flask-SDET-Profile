from flask import Flask, render_template, request

app = Flask(__name__)

profile = {
    "name": "Anupam Chaudhary",
    "title": "SDET | Automation Test Engineer",
    "summary": "Automation engineer with experience in building scalable UI and API automation frameworks using Python.",
    "skills": [
        "Python",
        "Selenium",
        "Playwright",
        "Pytest",
        "TOSCA Automation",
        "API Testing",
        "CI/CD",
        "Git"
    ]
}

projects = [

{
"title": "Hybrid Test Automation Framework (UI & API)",
"role": "Lead Automation Engineer / Framework Developer",
"technologies": "Python, Selenium WebDriver, Requests, PyTest, Allure, JSON",
"description": "Developed a comprehensive hybrid automation framework validating both frontend UI and backend APIs. The framework focused on modular design, scalability and faster execution through parallel testing.",
"contributions": [
"Built API automation layer using Requests library with reusable wrappers for REST methods (GET, POST, PUT, DELETE).",
"Developed scalable UI automation framework using Selenium WebDriver and Page Object Model (POM).",
"Configured Pytest as the test runner with shared fixtures using conftest.py.",
"Implemented data-driven testing using JSON and Excel datasets.",
"Integrated Allure reports and custom logging to enhance debugging and execution insights."
]
},

{
"title": "Playwright UI Automation Framework",
"role": "Automation Engineer",
"technologies": "Python, Playwright, Pytest, Page Object Model, Allure Reports",
"description": "Developed a modern UI automation framework using Playwright with Python to improve test stability and execution speed across multiple browsers.",
"contributions": [
"Implemented Page Object Model architecture for improved maintainability.",
"Automated cross-browser testing across Chromium, Firefox and WebKit.",
"Used Pytest fixtures for browser setup and reusable test configurations.",
"Implemented screenshot capture and video recording on test failures.",
"Integrated Allure reporting for detailed execution reports and test analytics."
]
},
{
"title": "Selenium with Python UI Automation Framework",
"role": "Automation Engineer",
"technologies": "Python, Playwright, Pytest, Page Object Model, Allure Reports",
"description": "Developed a modern UI automation framework using Playwright with Python to improve test stability and execution speed across multiple browsers.",
"contributions": [
"Implemented Page Object Model architecture for improved maintainability.",
"Automated cross-browser testing across Chromium, Firefox and WebKit.",
"Used Pytest fixtures for browser setup and reusable test configurations.",
"Implemented screenshot capture and video recording on test failures.",
"Integrated Allure reporting for detailed execution reports and test analytics."
]
},

{
"title": "Enterprise UI Automation using TOSCA",
"role": "Automation Test Engineer",
"technologies": "Tricentis TOSCA, Model-Based Testing, TestCase Design",
"description": "Implemented enterprise-grade automation solutions using Tricentis TOSCA for business-critical applications with focus on maintainable test case design and efficient regression execution.",
"contributions": [
"Created reusable modules and components using TOSCA model-based automation.",
"Designed automated regression test suites for enterprise web applications.",
"Executed large-scale regression cycles across multiple environments.",
"Improved test coverage through reusable automation modules.",
"Collaborated with QA and business teams to maintain traceability between requirements and automated tests."
]
},

{
"title": "API Automation Framework",
"role": "Automation Engineer",
"technologies": "Python, Requests Library, Pytest, JSON, Allure",
"description": "Developed a lightweight API automation framework for validating REST services and backend integrations.",
"contributions": [
"Implemented reusable API client using Python Requests library.",
"Automated validation of REST endpoints including authentication and payload validation.",
"Designed data-driven tests using JSON files.",
"Integrated Pytest fixtures for environment configuration.",
"Generated Allure reports to visualize API execution results."
]
},

{
"title": "CI/CD Integrated Automation Pipeline",
"role": "Automation Engineer",
"technologies": "Git, Jenkins, Docker, Pytest, Selenium",
"description": "Integrated automation frameworks with CI/CD pipelines to enable continuous testing and faster release cycles.",
"contributions": [
"Configured Jenkins pipelines to automatically trigger automation tests on code commits.",
"Containerized automation framework using Docker for consistent execution environments.",
"Integrated automated test execution with build pipelines.",
"Published automation reports as part of CI/CD pipeline artifacts.",
"Improved release quality by integrating automated regression tests in deployment workflows."
]
}

]


@app.route("/")
def home():
    return render_template("index.html", profile=profile, projects=projects)


@app.route("/contact", methods=["POST"])
def contact():

    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    print(name, email, message)

    return "Message received successfully!"


if __name__ == "__main__":
    app.run(debug=True)