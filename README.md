# Python tests with GitHub Actions

[![Python CI](https://github.com/Yeswant0106/python-gitflow-ci/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Yeswant0106/python-gitflow-ci/actions/workflows/ci.yml)

A small arithmetic module for practicing branch-based development and automated tests.

From the repository root, use Python 3.12 in a virtual environment.

~~~sh
cd gitflow-demo
python -m pip install -r requirements.txt
python -m flake8 .
python -m pytest -q
~~~

The [workflow](.github/workflows/ci.yml) runs these checks on pushes and pull requests. Try changing [subtract](gitflow-demo/app.py) on a feature branch and check the test results before merging.
