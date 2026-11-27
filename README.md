# Analysis Toolkits

One page for nine open scientific analysis toolkits built by George Dickinson with Claude Code (Anthropic). Each
toolkit is its own repository; this one builds a combined static showcase: every toolkit's demo site plus an index
with a role finder and a searchable table of all 191 tools.

![Showcase](docs/img/showcase.png)

## The toolkits

| Toolkit | Field | Tools (routine / advanced) | Highlights |
|---|---|---|---|
| [fluorescence-toolkit](https://github.com/gddickinson/fluorescence-toolkit) | Widefield / confocal fluorescence | 20 (12 / 8) | background, bleach and drift correction, nuclei segmentation, colocalisation, FRAP, calcium imaging, deconvolution, Noise2Self denoising, unmixing, FRET, FLIM phasors |
| [smlm-tirf-toolkit](https://github.com/gddickinson/smlm-tirf-toolkit) | TIRF, SPT, PALM/STORM/DNA-PAINT | 20 (12 / 8) | MLE localisation at the CRLB, RCC drift correction, FRC, SOFI, Ripley/DBSCAN, tracking, MSD, HMM diffusion states, photobleaching step counting, qPAINT |
| [volume-imaging-toolkit](https://github.com/gddickinson/volume-imaging-toolkit) | Light-sheet / 3-D | 19 (12 / 7) | deskewing, stripe removal, stitching, multiview fusion, 3-D deconvolution, nuclei segmentation and lineage tracking, expansion factor |
| [em-toolkit](https://github.com/gddickinson/em-toolkit) | TEM, cryo-EM, tomography | 23 (15 / 8) | CTF estimation and correction, motion correction, dose weighting, particle picking, 2-D classification, FSC, tomographic reconstruction |
| [genomics-toolkit](https://github.com/gddickinson/genomics-toolkit) | NGS, variants, cancer genomics | 21 (13 / 8) | FASTQ QC, read mapping, germline and somatic calling, CNV segmentation, purity/ploidy, mutational signatures, CRISPR guides; Snakemake, Nextflow, Docker |
| [transcriptomics-toolkit](https://github.com/gddickinson/transcriptomics-toolkit) | Bulk, single-cell, spatial RNA-seq | 20 (12 / 8) | negative-binomial DE, GSEA, ComBat, clustering, markers, annotation, pseudotime, pseudobulk, Moran's I |
| [protein-structure-toolkit](https://github.com/gddickinson/protein-structure-toolkit) | Protein sequence and structure | 22 (15 / 7) | alignment, MSA, trees, coevolution (DCA), superposition, SASA, AlphaFold confidence, pore radius profiles, pockets |
| [assay-analytics-toolkit](https://github.com/gddickinson/assay-analytics-toolkit) | Screening, diagnostics, electrophysiology | 25 (17 / 8) | Z', B-score, dose-response, qPCR and LoD, method comparison, Westgard rules, ROC, kinetics, single-channel and noise analysis |
| [llm-evals-toolkit](https://github.com/gddickinson/llm-evals-toolkit) | Evaluating LLMs on science | 21 (12 / 9) | unit-aware scoring, CIs, paired tests, power, clustered errors, rater agreement, calibration, Elo/Bradley-Terry, IRT, judge bias, contamination |

All of them share one architecture: each tool is declared once in a registry (parameters with tooltip text, help,
a synthetic demo with known ground truth, references), and the command line, the local web app, the static demo
site and the tests are generated from it. Every demo reports how close the method gets to the known answer.

## Build and view the showcase

The toolkits must sit next to this folder (as sibling checkouts). Then:

```bash
./start.sh                    # builds site/ if missing, serves http://127.0.0.1:8279 and opens it
./stop.sh                     # stops it
./app.sh status               # also: ./app.sh start | stop | restart  [--port N] [--open]
```

On a Mac you can also double-click **Start.command** / **Stop.command** in Finder (they run the same
commands in a Terminal window). The first start uses `$PYTHON`, `./.venv` or `python3` if it has the packages in `requirements-web.txt`;
otherwise it creates `./.venv` and installs them (about a minute). The server runs in the background (log:
`.run/web.log`); `./stop.sh` also stops one the Project Hub started from this folder. In a terminal or on Windows:
`pip install -r requirements-web.txt` then `python run_web.py` (Ctrl-C stops it).

To rebuild by hand: `python scripts/build_showcase.py` (builds site/: each toolkit's static site + index, ~25 MB).

`--only fluorescence-toolkit ...` builds a subset; `--src DIR` points at another folder of checkouts.
`.github/workflows/pages.yml` clones every toolkit and publishes the showcase to GitHub Pages once the repositories
are public.

## Testing

`python -m pytest -q` (toolkit list, one real build when the siblings are present, the app's /api/info).

## Credits

Designed and directed by George Dickinson; written with Claude Code (Anthropic). MIT licence. Methods are credited
on each tool's page.
