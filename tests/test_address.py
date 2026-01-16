import pandas as pd
from transform.address import add_city_district

def test_add_city_district_normal():
    df = pd.DataFrame({
        "address": ["Quận 1, TP.HCM"]
    })

    result = add_city_district(df)

    assert result.loc[0, "district"] == "Quận 1"
    assert result.loc[0, "city"] == "TP.HCM"


def test_add_city_district_nationwide():
    df = pd.DataFrame({
        "address": ["Toàn quốc"]
    })

    result = add_city_district(df)

    assert result.loc[0, "city"].lower() == "toàn quốc"
