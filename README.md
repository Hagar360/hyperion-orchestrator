# Hyperion AI Cluster Orchestrator

CS 201 Algorithm Design project, Fall 2026-2027. Four cases, 15 tasks. Every task implements and compares at least two approaches with basic-operation counters from the shared harness (`common/harness.py`).

## Directory map

| Required name | Folder | Topic |
|---|---|---|
| Case_1 | `case_1_queue_pipeline` | Sorting, duplicates, search, merging |
| Case_2 | `case_2_resource_allocation` | Knapsack variants and packing |
| Case_3 | `case_3_rack_combinatorics` | Hanoi, wear, Fibonacci, min/max |
| Case_4 | `case_4_code_audit` | Complexity, defects, optimization |

Other folders: `common/` (shared harness), `tests/` (all tests), `results/` (CSV tables and plots), `report/` (technical report).

## Setup

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run all tests

```
python -m pytest -q
```

## Run each case

Case 1:

```
python -m case_1_queue_pipeline.sorting_table
python -m case_1_queue_pipeline.crossover
python -m case_1_queue_pipeline.breakeven
```

Case 2:

```
python -m case_2_resource_allocation.run_task_2_1
python -m case_2_resource_allocation.run_task_2_2
python -m case_2_resource_allocation.run_task_2_3
python -m case_2_resource_allocation.run_task_2_4
python -m case_2_resource_allocation.save_case2_results
```

Case 3:

```
python -m case_3_rack_combinatorics.wear
python -m case_3_rack_combinatorics.benchmark_fibonacci
python -m case_3_rack_combinatorics.draw_tree
```

Case 4:

```
python -m case_4_code_audit.benchmark
```

Case 3 and Case 4 have their own README with the derivations.

## Results

CSV tables and PNG plots are written to `results/`.