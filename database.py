import pandas as pd
import os

ARQUIVO = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "dados.csv"
)


def salvar_dado(dado):

    if os.path.exists(ARQUIVO):

        df = pd.read_csv(
            ARQUIVO,
            sep=";",
            dtype={"codigo": str, "material": str},
            keep_default_na=False
        )

    else:

        df = pd.DataFrame(
            columns=[
                "codigo",
                "material",
                "formulacao",
                "peso",
                "usuario"
            ]
        )

    valor_codigo = dado.get("codigo")
    if valor_codigo is None or pd.isna(valor_codigo):
        codigo = ""
    else:
        codigo = str(valor_codigo).strip()

    if codigo.casefold() in {"", "none", "nan", "<na>"}:
        codigo = ""

    valor_material = dado.get("material")
    if valor_material is None or pd.isna(valor_material):
        material = ""
    else:
        material = str(valor_material).strip()

    if material.casefold() in {"", "none", "nan", "<na>"}:
        material = ""
    else:
        material = material.upper()

    formulacao = str(
        dado["formulacao"]
    ).strip().upper()

    peso = round(
        float(dado["peso"]),
        2
    )

    if codigo and not df.empty:
        codigos_existentes = (
            df["codigo"]
            .astype(str)
            .str.strip()
            .str.casefold()
        )
        pesos_existentes = pd.to_numeric(
            df["peso"],
            errors="coerce"
        ).round(2)

        registro_duplicado = (
            (codigos_existentes == codigo.casefold())
            & (pesos_existentes == peso)
        )

        if registro_duplicado.any():
            return False

    novo = pd.DataFrame([{

        "codigo": codigo,
        "material": material,
        "formulacao": formulacao,
        "peso": peso,
        "usuario": dado["usuario"]

    }])

    df = pd.concat(
        [df, novo],
        ignore_index=True
    )

    df.to_csv(
        ARQUIVO,
        index=False,
        sep=";"
    )

    return True


def carregar_dados():

    if os.path.exists(ARQUIVO):

        return pd.read_csv(
            ARQUIVO,
            sep=";"
        )

    return pd.DataFrame(
        columns=[
            "codigo",
            "material",
            "formulacao",
            "peso",
            "usuario"
        ]
    )


def limpar_banco():

    df = pd.DataFrame(
        columns=[
            "codigo",
            "material",
            "formulacao",
            "peso",
            "usuario"
        ]
    )

    df.to_csv(
        ARQUIVO,
        index=False,
        sep=";"
    )