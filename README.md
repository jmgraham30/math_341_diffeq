# MATH 341 Differential Equations Course Materials

[Course Website](https://math341diffeq.netlify.app/)

The course uses Python for the notes, worked examples, topics, reviews and the four computing labs. There are two ways to run the code:

1. **Google Colab (what students use).** Nothing to install: click an **Open in Colab** badge (below, or on the course website) and sign in with any Google account. Everything the course uses (numpy, scipy, matplotlib, sympy) is preinstalled in Colab.
2. **Your own computer, or a campus computer.** For students without a Google account or when Colab is down, and for the instructor. Create the `diffeq_py` environment below. Its versions match Colab's, so code behaves the same in both places.

## Versions

| | Colab default runtime (Dec 2026) | `diffeq_py_environment.yml` |
|---|---|---|
| Python | 3.13.18 | 3.13 |
| numpy | 2.4.6 | 2.4 |
| scipy | 1.16.3 | 1.16 |
| matplotlib | 3.10.0 | 3.10 |
| sympy | 1.14.0 | 1.14 |

All of the course code (every code block on the website and the four labs) was run under these Colab versions on 2026-12-22 with no errors. The instructor's machine renders the website with a newer environment (Python 3.14, numpy 2.4, scipy 1.17, matplotlib 3.10, sympy 1.14), so the code is known to work on both.

## Setup on your own computer with conda (recommended)

You need [Miniforge](https://github.com/conda-forge/miniforge) (recommended) or another [conda](https://docs.conda.io/en/latest/) installation. In a terminal, from the folder that contains `diffeq_py_environment.yml` (download it from this repository, or clone the repository):

```bash
conda env create -f diffeq_py_environment.yml
conda activate diffeq_py
python -m ipykernel install --user --name diffeq_py --display-name "Python (diffeq_py)"
jupyter lab
```

Open the notebook and select the **"Python (diffeq_py)"** kernel. To run a lab or a course page this way, download the notebook first (in Colab: **File > Download .ipynb**).

## Setup with uv (alternative)

If you use [uv](https://docs.astral.sh/uv/) ([installation guide](https://docs.astral.sh/uv/getting-started/installation/)):

```bash
git clone https://github.com/jmgraham30/math_341_diffeq.git
cd math_341_diffeq
uv venv --python 3.13          # uv downloads Python 3.13 if needed
source .venv/bin/activate      # Windows: .venv\Scripts\activate
uv pip install "numpy==2.4.*" "scipy==1.16.*" "matplotlib==3.10.*" "sympy==1.14.*" ipython ipykernel jupyterlab
python -m ipykernel install --user --name diffeq_py --display-name "Python (diffeq_py)"
jupyter lab
```

## Keeping the versions in step with Colab

Colab updates its default runtime a few times a year. Its current package versions are listed at [googlecolab/backend-info](https://github.com/googlecolab/backend-info) (`os-info.txt` for Python, `pip-freeze.txt` for packages), and past runtimes at the [runtime version FAQ](https://research.google.com/colaboratory/runtime-version-faq.html). Before each semester:

1. Update the versions in `diffeq_py_environment.yml` and in the table above to Colab's.
2. In an environment with those versions, run `python3 tools/run_all_code.py` from the repository root. It runs every code block of every page and every lab notebook and reports any that fail.

The website pages' Colab copies load the course plotting style (`styles/`) from the `main` branch on GitHub, so they work once the semester's branch is merged into `main`.

## Access to Jupyter Notebooks

Click any badge below to open that notebook directly in Google Colab — no installation required. See the [course website](https://math341diffeq.netlify.app/) for the notes, examples, and topics these notebooks accompany.

### Reference

| Notebook | Open in Colab |
|---|---|
| Calculus Review | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/calc_review.ipynb) |
| Python Tutorial | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/py_tutorial.ipynb) |

### Notes

| Notebook | Open in Colab |
|---|---|
| Notes 1 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_01.ipynb) |
| Notes 2 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_02.ipynb) |
| Notes 2.5 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_02_r01.ipynb) |
| Notes 3 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_03.ipynb) |
| Notes 3.5 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_03_r01.ipynb) |
| Notes 3.6 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_03_r02.ipynb) |
| Notes 4 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_04.ipynb) |
| Notes 5 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_05.ipynb) |
| Notes 6 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_06.ipynb) |
| Notes 7 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_07.ipynb) |
| Notes 8 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_08.ipynb) |
| Notes 9 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_09.ipynb) |
| Notes 10 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_10.ipynb) |
| Notes 11 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_11.ipynb) |
| Notes 12 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_12.ipynb) |
| Notes 12.5 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_12_r01.ipynb) |
| Notes 13 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/notes_13.ipynb) |

### Examples

| Notebook | Open in Colab |
|---|---|
| Examples 1 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/examples_01.ipynb) |
| Examples 2 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/examples_02.ipynb) |
| Examples 2.5 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/examples_02_r01.ipynb) |
| Examples 3 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/examples_03.ipynb) |
| Examples 4 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/examples_04.ipynb) |
| Examples 5 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/examples_05.ipynb) |
| Examples 6 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/examples_06.ipynb) |
| Examples 7 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/examples_07.ipynb) |
| Examples 8 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/examples_08.ipynb) |
| Examples 9 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/examples_09.ipynb) |
| Examples 10 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/examples_10.ipynb) |
| Examples 11 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/examples_11.ipynb) |

### Topics

| Notebook | Open in Colab |
|---|---|
| Topics 1 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_01.ipynb) |
| Topics 2 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_02.ipynb) |
| Topics 3 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_03.ipynb) |
| Topics 4 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_04.ipynb) |
| Topics 5 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_05.ipynb) |
| Topics 6 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_06.ipynb) |
| Topics 6.5 (Convolution) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_06_r01.ipynb) |
| Topics 7 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_07.ipynb) |
| Topics 8 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_08.ipynb) |
| Topics 9 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_09.ipynb) |
| Topics 10 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_10.ipynb) |
| Topics 11 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_11.ipynb) |
| Topics 11.5 (Nonhomogeneous systems) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_11_r01.ipynb) |
| Topics 12 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/topics_12.ipynb) |

### Review

| Notebook | Open in Colab |
|---|---|
| Review 1 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/review_01.ipynb) |
| Exam 2 Review | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/review_02.ipynb) |
| Laplace transform summary | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/laplace_summary.ipynb) |
| Exam 3 Review | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/review_03.ipynb) |
| Systems summary | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/systems_summary.ipynb) |
| Exam 4 Review | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/jmgraham30/math_341_diffeq/blob/main/_site/review_04.ipynb) |



## License

[![CC BY-NC-SA 4.0][cc-by-nc-sa-shield]][cc-by-nc-sa]

This work is licensed under a
[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License][cc-by-nc-sa].

[![CC BY-NC-SA 4.0][cc-by-nc-sa-image]][cc-by-nc-sa]

[cc-by-nc-sa]: http://creativecommons.org/licenses/by-nc-sa/4.0/
[cc-by-nc-sa-image]: https://licensebuttons.net/l/by-nc-sa/4.0/88x31.png
[cc-by-nc-sa-shield]: https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg