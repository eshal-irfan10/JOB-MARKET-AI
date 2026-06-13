import plotly.express as px

def bar_chart(df, x, y, title):

    fig = px.bar(
        df,
        x=x,
        y=y,
        title=title
    )

    return fig


def pie_chart(df, names, title):

    fig = px.pie(
        df,
        names=names,
        title=title
    )

    return fig


def histogram(df, column, title):

    fig = px.histogram(
        df,
        x=column,
        title=title
    )

    return fig