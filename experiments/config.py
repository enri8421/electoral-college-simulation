"""Small command-line settings shared by the experiments."""

import pathlib

import pydantic
import pydantic_settings


class Config(pydantic_settings.BaseSettings):
    model_config = pydantic_settings.SettingsConfigDict(
        cli_kebab_case=True,
        cli_implicit_flags=True,
    )

    trials: pydantic.PositiveInt = 1000
    seed: int = 2
    output: pathlib.Path = pathlib.Path("results")
    show: bool = False
