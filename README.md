# Pokemon Recognizer

A simple convolutional neural network (CNN) project to recognize Pokémon from images. The project uses PyTorch and Jupyter notebooks to build and train a classifier on scraped and labeled images.

## What's in this repo

- `cnn.ipynb`: Main CNN training/evaluation notebook
- `dataset_transformer.ipynb`: Preprocessing and dataset transformation notebook
- `PokemonDataset.py`: Custom PyTorch `Dataset` used by the notebooks
- `pokemon_image_scraper.py`: Simple scraper to collect Pokémon images
- `pokemon_labeler.py`: Helper for labeling images and producing CSVs
- `pokemon_data.csv`: Source metadata for Pokémon (e.g., names, types)
- `pokemon_labels.csv`: Labels mapping for images
- `image_dataset/` (ignored): Raw images folder
- `cnn_model_checkpoints/` (ignored): Saved model checkpoints (`*.pth`)
- `transformed_dataset.csv` (ignored): Large derived dataset

## Setup

1) Create and activate a virtual environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate  # macOS/Linux
# On Windows: .venv\\Scripts\\activate
```

2) Install dependencies (typical stack used by the notebooks):

```bash
pip install torch torchvision torchaudio pandas numpy scikit-learn pillow requests beautifulsoup4 jupyter matplotlib
```

If you prefer, pin exact versions and/or add a `requirements.txt` later.

## Datasets and files

- Raw images live in `image_dataset/` (ignored by git).
- Large derived CSV `transformed_dataset.csv` is ignored by git. Recreate it via `dataset_transformer.ipynb` if needed.
- Model checkpoints are saved in `cnn_model_checkpoints/` and ignored by git.

## Usage

1) Scrape or assemble images (optional):

```bash
python pokemon_image_scraper.py
```

2) Prepare/transform datasets in the notebook:

- Open `dataset_transformer.ipynb` in Jupyter and run the cells to generate the transformed dataset as needed.

3) Train/evaluate the CNN:

- Open `cnn.ipynb`, adjust hyperparameters and paths as needed, and run the cells. Checkpoints will be saved to `cnn_model_checkpoints/`.

## Notes

- Large/binary artifacts are intentionally excluded from version control to keep the repo lightweight. See `.gitignore` for details.
- If you intend to collaborate, consider adding a `requirements.txt` and a short section on dataset regeneration steps so others can reproduce results.


