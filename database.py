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

    if not df.empty:
        registros_duplicados = pd.Series(False, index=df.index)

        if codigo:
            registros_duplicados |= (
                df["codigo"]
                .astype(str)
                .str.strip()
                .str.casefold()
                == codigo.casefold()
            )

        if material:
            registros_duplicados |= (
                df["material"]
                .astype(str)
                .str.strip()
                .str.upper()
                == material
            )

        if registros_duplicados.any():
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