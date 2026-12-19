Contributing to flake8-typing

We advise setting up a virtual environment first:

```
$ python3 -m venv env
$ source env/bin/activate
$ pip install -e . --group=dev
```

## Tests and formatting

To format your code with isort and black, run:

```
$ isort flake8_pyi
$ black flake8_pyi
```

If you want, you can also run locally the commands that GitHub Actions runs. Look in .github/workflows/ to find the commands. For example, to run tests:

```
$ python3 -m pytest -vv
```