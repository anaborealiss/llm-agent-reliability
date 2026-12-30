# Evaluating the Reliability of LLM Agents in Multi-Turn Customer Service Dialogues

## Project overview

This project investigates the reliability of tool-using LLM agents under different conversational conditions in a simulated customer service environment.

Two models were evaluated:

- Gemma 4 31B IT
- Mistral Small 3.2 24B Instruct

The experiment includes 25 base scenarios with four variants each. Each variant was tested three times with both models, resulting in 600 experimental runs.

## Project files

| File | Description |
|---|---|
| `backend.py` | Simulated order management system |
| `agent.py` | Agent implementation and rule-based evaluation |
| `scenarios.py` | Base scenarios and expected results |
| `phrasing_variants.py` | Variants of user messages |
| `generate_scenarios.py` | Generation of scenario variants |
| `experiment_runner.py` | Main experiment runner |
| `llm_judge.py` | Evaluation of final assistant responses |
| `failure_taxonomy.py` | Classification of detected failures |
| `analyse_results.py` | Analysis of experimental results |
| `significance_testing.py` | Statistical tests |
| `test_backend.py` | Backend tests |

## Installation

Python 3 is required.

Install the required libraries:

```bash
python3 -m pip install -r requirements.txt
```

## API configuration

The models are accessed through the Berget AI API.

Set the API key as an environment variable:

```bash
export BERGET_API_KEY="your_api_key"
```

An API key is required only for running new dialogues and their automatic evaluation.

## Running the experiment

To test the backend:

```bash
python3 test_backend.py
```

To run the main experiment:

```bash
python3 experiment_runner.py
```

The runner appends new results to `main_results.jsonl`. Before running a new experiment, back up the original results and change the output filename in `experiment_runner.py`.

## Experimental results

- `main_results.jsonl` — results of all 600 experimental runs.
- `main_run.log` — main experiment log.
- `pilot_runner_results.jsonl` — pilot experiment results.
- `temperature_test.jsonl` — results of temperature testing.
- `manual_review_complete_mac.xlsx` — manual review of selected dialogues.

## Results analysis

To analyse the existing experimental results:

```bash
python3 analyse_results.py
```

To perform the statistical tests:

```bash
python3 significance_testing.py
```

An API key is not required for these two scripts.

## Data

All orders, addresses and customer dialogues used in the experiment are fictional. No real customer data was used.