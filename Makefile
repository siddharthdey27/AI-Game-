run:
	uvicorn app:app --reload
test:
	pytest -q
eval:
	python eval/run_eval.py
