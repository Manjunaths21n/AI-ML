# Copilot instructions for AI-ML

## Project overview

Personal learning repository for Python and data-science fundamentals on the path to AI/ML.
Code is educational: clarity and explanation matter more than performance or abstraction.
There is no build system, test suite, or dependency manifest.

## Repository structure

Learning material is organized by topic folder:

- `Python/` – core Python fundamentals
- `NumPy/` – NumPy arrays and numerical computing
- `Pandas/` – Pandas Series and DataFrame
- `Matplotlib-Seaborn/` – data visualization (`Matplotlib-Fundamental.py`, `Seaborn-Fundamental.py`; charts are saved to a git-untracked `plots/` folder)

Place new lessons in the folder matching their library/topic.

## File conventions

- `Fundamental.py` / `*-Fundamental.py` – the main guided lesson for a topic
  (e.g. `Pandas/Panda-series-Fundamental.py`, `Pandas/Pandas-dataframe-Fundamental.py`).
- `Practice.py` / `*-ex1.py` – hands-on exercises and scratch work by the learner.
- Pandas files use the `Panda-series-*.py` / `Pandas-dataframe.py` naming pattern.
- Do not rename or overwrite the learner's existing practice files unless asked.

## Lesson style (follow for new `Fundamental.py`-style files)

1. Module docstring describing the topic, with install instructions
   (e.g. `python -m pip install numpy`) and `Run this file with: python <file>.py`.
2. Code inside `main()` guarded by `if __name__ == "__main__":`.
3. Numbered sections (`# 1. ...`, `# 2. ...`); NumPy lessons use a `section(title)` helper
   that prints `=== title ===`.
4. Print every result with a descriptive label so running the file teaches something.
5. Short inline comments explaining the *why* (e.g. "range stops before 4").
6. End the file with a `# Practice ideas:` comment block of 4–5 exercises.
7. Use small, concrete, beginner-friendly data (e.g. weekly sales by day).

See `Python/Fundamental.py` and `NumPy/Fundamental.py` as reference examples.

## Running code

```powershell
python <Folder>\<File>.py
```

Dependencies (install as needed): `numpy`, `pandas`, later `matplotlib`, `seaborn`.

## Notes for agents

- The developer is learning; explain concepts briefly when changing or adding code.
- Prefer idiomatic, modern APIs (e.g. `np.random.default_rng`, `&`/`|` for Series masks).
- `agent-memory.md` is a learning note about AI agent memory, not project configuration.
