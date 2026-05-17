## Utility functions for predictive equipment monitoring
def calculate_health_score(
    air_temperature,
    torque
):

    score = 100 - (
        (air_temperature - 250) * 0.2
        + torque * 0.5
    )

    if score < 0:
        score = 0

    return round(score, 2)