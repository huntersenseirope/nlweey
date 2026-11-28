# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Factor-premium forecasters."""

from ml4t.models.forecasters.ar import AR1FactorForecaster
from ml4t.models.forecasters.ewma import EWMABaseFactorForecaster
from ml4t.models.forecasters.mean import ExpandingMeanFactorForecaster

__all__ = [
    "AR1FactorForecaster",
    "EWMABaseFactorForecaster",
    "ExpandingMeanFactorForecaster",
]
