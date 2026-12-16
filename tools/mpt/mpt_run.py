# Key-safe wrapper for MoneyPrinterTurbo CLI: injects PIXABAY_API_KEY from env in memory (never into config.toml).
# Run from inside the MPT folder. Use --custom-audio-file (Kokoro/Gemini) because edge-tts is blocked by the proxy CA.
import os, sys
sys.path.insert(0, os.getcwd())
from app.config import config
config.app["pixabay_api_keys"] = [os.environ["PIXABAY_API_KEY"]]
config.app["video_source"] = "pixabay"
import cli
sys.exit(cli.run_cli())
