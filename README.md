# Drone Work

Coastal drone mapping, photogrammetry and spatial data analysis using Python.

This repository holds my work portfolio as a licensed remote pilot and insights analyst. It covers drone mapping, photogrammetry and reproducible coastal analysis, with the data and notebooks behind each project.

**Portfolio website:** <https://mbusani.github.io/Drone-Work/>

![Narrabeen beach elevation profile, PF4, 27 April 1976](Images/beach_profile.png)

## Contents

| Path | What it holds |
| --- | --- |
| [`docs/`](docs/) | The portfolio website (static HTML and CSS, served by GitHub Pages) |
| [`Data/profile.csv`](Data/profile.csv) | Five survey observations of Narrabeen profile PF4, 27 April 1976 |
| [`Notebooks/`](Notebooks/) | Jupyter notebooks for the analysis |
| [`Images/`](Images/) | Figures produced by the notebooks |

### Selected work

| Entry | Stage |
| --- | --- |
| [Reading a beach profile](docs/profile.html) | Complete case study |
| [Mapping a patch of dry ground](docs/mapping.html) | Planned field study |
| [Comparing two survey dates](docs/change.html) | Planned analysis |

## Quick start

The worked example needs only the Python standard library:

```bash
python docs/profile.py
# Endpoint elevation difference across the transect: -7.96 m
```

To run the notebooks:

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
jupyter lab Notebooks/01_inspect_survey_data.ipynb
```

The notebook finds `Data/` whether it is launched from the repository root or from `Notebooks/`. It saves its chart to `Images/beach_profile.png`.

## Data

| Column | Meaning |
| --- | --- |
| `profile` | Survey transect identifier (PF4) |
| `date` | Survey date (ISO 8601) |
| `chainage_m` | Distance along the transect, in metres |
| `elevation_m_AHD` | Elevation in metres above Australian Height Datum |
| `method` | Survey method (Emery) |

Source: Turner et al. (2017), Narrabeen–Collaroy beach survey dataset, Dryad, [doi:10.5061/dryad.28g01](https://doi.org/10.5061/dryad.28g01). The five-row extract follows Tristan Salles' [teaching notebook](https://tristansalles.github.io/Coast/coastevol/selectprofiles.html).

`docs/profile.csv` is a copy of `Data/profile.csv` that visitors can download from the website. If you change one, update the other.

## Website

The site is plain HTML and CSS, with no build step. The home page draws its beach cross-section from the PF4 data with a short script, and the type is Archivo from Google Fonts. 
The homepage background video (`docs/media/waves-*.mp4`) is free stock footage by [Arnis Rascal on Pexels](https://www.pexels.com/video/top-view-of-breaking-waves-on-the-beach-10540776/), credited on the page. It's a placeholder: swap in your own Mavic footage by replacing those files and `waves-poster.jpg`, then delete the credit line in `docs/index.html`. Keep each file under about 10 MB so the page loads quickly.

To preview it locally:

```bash
python -m http.server --directory docs 8000
# open http://localhost:8000
```

**Publishing on GitHub Pages (one-time setup):** go to *Settings → Pages*. Under *Build and deployment*, set the source to **Deploy from a branch**, then choose branch **`main`** and folder **`/docs`**. The site is published at the address above, and every push to `main` redeploys it.

## Issue tracking

Tasks are tracked with [beads](https://github.com/gastownhall/beads) (`bd`). Issues use the `drone-` prefix.

```bash
bd ready              # Tasks with nothing blocking them
bd create "Title" -t task -p 2
bd close <id>
```

See [AGENTS.md](AGENTS.md) for the full workflow.
