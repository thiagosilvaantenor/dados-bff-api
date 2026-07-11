from dynaconf import Dynaconf
import os

# Unico lugar que sabe da existencia do Dynaconf
settings = Dynaconf(
    envvar_prefix="DADOS",
    settings_files=["settings.toml", ".secrets.toml"],
    enviroments=True,
    env="development",
)

# Truque para a AWS Lambda: Se detetarmos que estamos na AWS (onde esta variável de sistema existe),
# forçamos o Dynaconf a usar o bloco [production]
if os.environ.get("AWS_EXECUTION_ENV"):
    settings.setenv("development")
