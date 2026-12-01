from toga_chart import Chart


def test_enabled():
    """Like the Canvas it draws on, a chart is always enabled."""
    chart = Chart()
    assert chart.enabled

    chart.enabled = False
    assert chart.enabled
