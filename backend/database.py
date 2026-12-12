
from tinydb import TinyDB
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent

db = TinyDB(BASE_DIR / "predictions.json")

history_table = db.table("prediction_history")


def save_prediction(input_data, predicted_energy):

    record = {
        "input": input_data,
        "predicted_energy_kwh": predicted_energy,
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    history_table.insert(record)


def get_predictions():

    return history_table.all()


def clear_predictions():

    history_table.truncate()
