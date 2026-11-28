# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Pipeline-level config types."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class MapperConfig:
    """Config for asset-return or weight mappers."""

    model_name: str = "beta_lambda"
