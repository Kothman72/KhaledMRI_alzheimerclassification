from pathlib import Path

# Part of the notebook URL after /code/
KERNEL_SLUG = "kothman72yahoocom/khaledmri-alzheimerclassification"

OUTPUT_DIR = Path(__file__).resolve().parent / "artifacts"

# The notebook saves its best checkpoint to /kaggle/working/alzheimer_checkpoints/best_model.keras
MODEL_FILENAME = "best_model.keras"
MODEL_PATH = OUTPUT_DIR / MODEL_FILENAME

# Same order as sorted(class_labels) in the notebook
CLASS_NAMES = ["MildDemented", "ModerateDemented", "NonDemented", "VeryMildDemented"]
IMG_SIZE = (128, 128)


def _find_model():
    if MODEL_PATH.is_file():
        return MODEL_PATH
    # kernels_output may keep the notebook's sub-folders
    return next(OUTPUT_DIR.rglob(MODEL_FILENAME), None)


def get_model_path():
    """Return the local model path, downloading it from the Kaggle notebook output on first use."""
    model_path = _find_model()
    if model_path:
        return model_path

    from kaggle.api.kaggle_api_extended import KaggleApi

    api = KaggleApi()
    api.authenticate()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    api.kernels_output(KERNEL_SLUG, path=str(OUTPUT_DIR))

    model_path = _find_model()
    if not model_path:
        raise FileNotFoundError(
            f"Expected {MODEL_FILENAME} in {OUTPUT_DIR}. Check the notebook outputs."
        )
    return model_path
