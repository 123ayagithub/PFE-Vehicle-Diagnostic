from scenarios import (
    scenario_missing_frame,
    scenario_abnormal_frequency,
    scenario_abrupt_torque_variation,
    scenario_combined
)


def main():
    scenarios = {
        "missing_frame": scenario_missing_frame(),
        "abnormal_frequency": scenario_abnormal_frequency(),
        "abrupt_torque": scenario_abrupt_torque_variation(),
        "combined": scenario_combined(),
    }

    for name, df in scenarios.items():
        print("\n==============================")
        print(f"Scénario : {name}")
        print(f"Nombre de trames : {len(df)}")
        print(df.head())


if __name__ == "__main__":
    main()