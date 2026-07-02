from src.interface.data_loader import load_dataset
from src.simulation.scenarios import (
    scenario_missing_frame,
    scenario_abnormal_frequency,
    scenario_abrupt_torque_variation,
    scenario_combined
)


def load_source(mode: str, scenario_name: str = ""):
    if mode == "dataset":
        return load_dataset()

    if mode == "simulateur":
        if scenario_name == "missing_frame":
            return scenario_missing_frame()
        elif scenario_name == "abnormal_frequency":
            return scenario_abnormal_frequency()
        elif scenario_name == "abrupt_torque":
            return scenario_abrupt_torque_variation()
        elif scenario_name == "combined":
            return scenario_combined()

    return load_dataset()