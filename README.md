# Palak Baisla | Portfolio

A Streamlit portfolio presenting my background, experience, projects, skills, and education. The site is built as a compact single-page profile with links to my work and contact details.

![Portfolio sections overview](docs/overview.svg)

<p align="center"><img src="assets/pfp.jpg" width="180" alt="Portrait of Palak Baisla"></p>

**Live site:** [portfolio-palakbaisla.streamlit.app](https://portfolio-palakbaisla.streamlit.app)

## What the site includes

- **Profile:** short introduction and contact links.
- **Experience:** software and AI work at Klipso Technologies.
- **Projects:** Klipso, PPE Detection, and AlgoCock satellite clock-bias prediction.
- **Skills:** programming, AI/LLM, backend tools, and languages.
- **Education and achievements:** university studies, certifications, and awards.

The project entries include links to their source or publication where available.

## Run locally

Requires Python 3. Install the dependency and start the Streamlit app:

```bash
git clone https://github.com/palakbaisla/portfolio.git
cd portfolio
python -m pip install -r requirements.txt
streamlit run app.py
```

Then open the local address printed by Streamlit (usually `http://localhost:8501`). The profile image is loaded from `assets/pfp.jpg`; keep that file in place when running or deploying the app.

## Deploy

The site is hosted on Streamlit Community Cloud. To deploy your own copy, connect the repository to Streamlit Community Cloud and set `app.py` as the entry point.

## Project structure

```text
.
├── app.py                 # Portfolio layout and content
├── assets/
│   └── pfp.jpg            # Profile image
├── docs/
│   └── overview.svg       # README overview graphic
└── requirements.txt       # Streamlit dependency
```

## Contact

- [GitHub](https://github.com/palakbaisla)
- [LinkedIn](https://www.linkedin.com/in/palakbaisla)
- [Email](mailto:palakbaisla80@gmail.com)
