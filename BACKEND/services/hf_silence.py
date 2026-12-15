# services/hf_silence.py

import os
import warnings
import logging

# --------------------------------------------------
# HARD OFFLINE MODE (CRITICAL FOR TRUTHLENS)
# --------------------------------------------------
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["HF_DATASETS_OFFLINE"] = "1"

# Disable symlink warnings (Windows fix)
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

# Disable HuggingFace telemetry
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"

# --------------------------------------------------
# PERFORMANCE & WARNING SILENCE
# --------------------------------------------------
# Disable tokenizer parallelism warning
os.environ["TOKENIZERS_PARALLELISM"] = "false"

# Disable HuggingFace progress bars
os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"

# Silence Python warnings
warnings.filterwarnings("ignore")

# --------------------------------------------------
# LOGGING CONTROL
# --------------------------------------------------
logging.getLogger("transformers").setLevel(logging.ERROR)
logging.getLogger("huggingface_hub").setLevel(logging.ERROR)
logging.getLogger("sentence_transformers").setLevel(logging.ERROR)
logging.getLogger("tqdm").setLevel(logging.CRITICAL)
logging.getLogger("shap").setLevel(logging.ERROR)

# Optional: silence transformers internal logging
try:
    from transformers import logging as hf_logging
    hf_logging.set_verbosity_error()
except Exception:
    pass
