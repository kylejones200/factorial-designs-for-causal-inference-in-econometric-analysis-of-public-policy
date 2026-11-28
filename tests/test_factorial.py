from main import fit, load


def test_cells_balanced():
    df = load()
    assert df.groupby(["Period", "Season"]).size().eq(6).all()


def test_anova_matches_article():
    _, table = fit(load())
    assert table.loc["C(Period)", "PR(>F)"] < 1e-10
    assert abs(table.loc["C(Season):C(Period)", "F"] - 4.154) < 0.01
