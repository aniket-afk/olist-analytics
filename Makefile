.PHONY: download clean_core clean_reviews clean_geo integrate views tableau test fmt

download:
	PYTHONPATH=src poetry run python -c "from olist_etl.download import fetch; fetch()"

clean_core:
	poetry run python -c "from olist_etl.clean_core import run; run()"

clean_reviews:
	poetry run python -c "from olist_etl.clean_reviews import run; run()"

clean_geo:
	poetry run python -c "from olist_etl.clean_geo import run; run()"

integrate:
	poetry run python -c "from olist_etl.integrate import run; run()"

views:
	poetry run python -c "from olist_etl.build_views import run; run()"

tableau:
	poetry run python -c "from olist_etl.to_tableau import run; run()"

test:
	poetry run pytest -q

fmt:
	poetry run ruff check --fix .
	poetry run black .
