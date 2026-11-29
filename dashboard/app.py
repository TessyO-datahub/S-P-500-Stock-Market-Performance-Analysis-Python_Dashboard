import pandas as pd
import plotly.express as px

from dash import (
    Dash,
    html,
    dcc,
    Input,
    Output
)


df = pd.read_csv(
    "../data/cleaned_stock_market_data.csv"
)

df['date'] = pd.to_datetime(df['date'])

df['year'] = df['date'].dt.year

# KPIs
total_symbols = df['symbol'].nunique()
total_records = len(df)

start_date = df['date'].min().date()
end_date = df['date'].max().date()

avg_close = round(
    df['close'].mean(),
    2
)


market_trend = (
    df.groupby('date')['close']
      .mean()
      .reset_index()
)

market_fig = px.line(
    market_trend,
    x='date',
    y='close',
    title='Average Daily Closing Price Across All Stocks'
)

market_fig.update_layout(
    template='plotly_white',
    title_x=0.5,
    xaxis_title='Date',
    yaxis_title='Average Closing Price ($)'
)


top_10_close = (
    df.groupby('symbol')['close']
      .max()
      .reset_index()
      .sort_values('close', ascending=False)
      .head(10)
)

price_fig = px.bar(
    top_10_close,
    x='symbol',
    y='close',
    text='close',
    color='close',
    title='Top 10 Stocks by Highest Closing Price'
)

price_fig.update_traces(
    texttemplate='$%{text:,.2f}',
    textposition='outside'
)


price_fig.update_layout(
    template='plotly_white',
    title_x=0.5,
    yaxis_title='Closing Price ($)',
    xaxis_title='Stock Symbol'
)

top_volume = (
    df.groupby('symbol')['volume']
      .sum()
      .reset_index()
      .sort_values('volume', ascending=False)
      .head(10)
)

top_volume['volume_billions'] = (
    top_volume['volume'] / 1_000_000_000
)

top_volume['volume_label'] = (
    top_volume['volume_billions']
    .round(1)
    .astype(str) + 'B'
)

volume_fig = px.bar(
    top_volume,
    x='symbol',
    y='volume_billions',
    color='volume_billions',
    text='volume_label',
    title='Top 10 Stocks by Total Trading Volume'
)

volume_fig.update_traces(
    textposition='outside'
)

volume_fig.update_layout(
    xaxis_title='Stock Symbol',
    yaxis_title='Trading Volume (Billions of Shares)',
    template='plotly_white'
)


volume_fig.update_coloraxes(
    colorbar_title="Volume (B)"
)

comparison_stocks = [
    'NVDA',
    'CHK',
    'BAC',
    'AAPL',
    'GE'
]


all_stocks = sorted(
    df['symbol'].unique()
    )



app = Dash(__name__)

app.layout = html.Div([

    html.Div([

    html.H1(
        "S&P 500 Stock Market Intelligence Dashboard",
        style={
            "backgroundColor": "#0F172A",
            "color": "white",
            "textAlign": "center",
            "padding": "20px",
            "borderRadius": "10px"
        }
    ),

    html.H4(
        "Historical Stock Performance Analysis (2014-2017)",
        style={
            "textAlign": "center",
            "color": "black",
            "padding": "10px"
        }
    )

]),

html.H3(
            'Select Stocks'
        ),

        dcc.Dropdown(
            options=[
                {'label': stock, 'value': stock}
                for stock in all_stocks
            ],
            value=all_stocks, 
            multi=True,
            id='stock_dropdown'
        ),

        html.Br(),
html.H3(
    "Select Year"
),

dcc.Dropdown(
    options=[
        {'label': year, 'value': year}
        for year in sorted(df['year'].unique())
    ],
    value=sorted(df['year'].unique()),
    multi=True,
    id='year_dropdown'
),

html.Br(),

html.H3(
    "Compare Stocks"
),

dcc.Dropdown(
    options=[
        {'label': stock, 'value': stock}
        for stock in all_stocks
    ],
    value=comparison_stocks,
    multi=True,
    id='comparison_dropdown'
),

html.Br(),

html.Br(),

    dcc.Tabs([

        dcc.Tab(
            label='Market Overview Analysis',

            children=[

                html.Div([

                    html.Div([
                        html.H3(total_symbols, id='total_symbols_kpi'),
                        html.P("TotalStock Symbols")
                    ], style={
                        "border": "1px solid lightgray",
                        "padding": "15px",
                        "width": "22%",
                        "textAlign": "center",
                        "borderRadius": "10px",
                        "backgroundColor": "#F8FAFC",
                        "boxShadow": "0px 2px 5px rgba(0,0,0,0.1)",
                        "color": "#1E40AF",
                        "fontWeight": "bold"
                    }),

                    html.Div([
                        html.H3(
    f"{total_records:,}",
    id='total_records_kpi'
),
                        html.P("Total Trading Records")
                    ], style={
                        "border": "1px solid lightgray",
                        "padding": "15px",
                        "width": "22%",
                        "textAlign": "center",
                        "borderRadius": "10px",
                        "backgroundColor": "#F8FAFC",
                        "boxShadow": "0px 2px 5px rgba(0,0,0,0.1)",
                        "color": "#1E40AF",
                        "fontWeight": "bold",        
                    }),
html.Div([
    html.H3(
        "2014-2017",
        id='date_range_kpi'
    ),
    html.P("Analysis Period")
],
style={
                        "border": "1px solid lightgray",
                        "padding": "15px",
                        "width": "22%",
                        "textAlign": "center",
                        "borderRadius": "10px",
                        "backgroundColor": "#F8FAFC",
                        "boxShadow": "0px 2px 5px rgba(0,0,0,0.1)",
                        "color": "#1E40AF",
                        "fontWeight": "bold",
}),

                    html.Div([
                       html.H3(
    f"${avg_close:,.2f}",
    id='avg_close_kpi'
),
                        html.P("Average Closing Price")
                    ], style={
                        "border": "1px solid lightgray",
                        "padding": "15px",
                        "width": "22%",
                        "textAlign": "center",
                        "borderRadius": "10px",
                        "backgroundColor": "#F8FAFC",
                        "boxShadow": "0px 2px 5px rgba(0,0,0,0.1)",
                        "color": "#1E40AF",
                        "fontWeight": "bold",    
                    })

                ], style={
                    "display": "flex",
                    "justifyContent": "space-between"
                }),

                dcc.Graph(
                    figure=market_fig
                ),

                dcc.Graph(
                    figure=price_fig
                ),

                dcc.Graph(
                    figure=volume_fig
                )

            ]
        ),

        dcc.Tab(
    label='Stock Performance Analysis',

    children=[

        html.H2(
            "Stock Performance Analysis",
            style={
                "textAlign": "center"
            }
        ),

        html.Br(),

        dcc.Graph(
            id='closing_price_chart'
        ),

        dcc.Graph(
            id="ohlc_chart"
        ),
        dcc.Graph(
            id="price_movement_chart"
        ),
        dcc.Graph(
            id="ma20_chart"
        ),

        dcc.Graph(
            id="ma50_chart"
        )
    ]
),

    dcc.Tab(
    label='Returns and Volatility Analysis',

    children=[

        html.H2(
            "Returns and Volatility Analysis",
            style={
                "textAlign": "center"
            }
        ),

        dcc.Graph(
            id='daily_return_chart'
        ),

        dcc.Graph(
            id='avg_return_chart'
        ),

        dcc.Graph(
            id='return_distribution_chart'
        ),

        dcc.Graph(
            id='volatility_chart'
        ),

        dcc.Graph(
            id='indexed_performance_chart'
        )

    ]
),

   dcc.Tab(
    label='Trading Volume Analysis',

    children=[

        html.H2(
            "Trading Volume Analysis",
            style={
                "textAlign": "center"
            }
        ),

        dcc.Graph(
            id='volume_trend_chart'
        ),

        dcc.Graph(
            id='average_volume_chart'
        ),

        dcc.Graph(
            id='volume_extremes_chart'
        ),

        dcc.Graph(
            id='volume_price_relationship_chart'
        )

    ]
)

    ]),

html.Hr(),

html.P(
    "Prepared by Tessy Odiley | Stock Market Performance Analysis Dashboard",
    style={
        "textAlign": "center",
        "color": "gray"
    }
)

])

@app.callback(
    Output(
    'total_symbols_kpi',
    'children'
    ),

    Output(
    'total_records_kpi',
    'children'
    ),

    Output(
    'date_range_kpi',
    'children'
    ),

    Output(
    'avg_close_kpi',
    'children'
    ),

    Output(
        "closing_price_chart",
        "figure"
    ),

    Output(
        "ohlc_chart",
        "figure"
    ),

    Output(
    "price_movement_chart",
    "figure"
    ),
    Output(
    "ma20_chart",
    "figure"
    ),
    Output(
    "ma50_chart",
    "figure"
    ),
    Output(
    "daily_return_chart",
    "figure"
    ),

    Output(
    "avg_return_chart",
    "figure"
    ),

    Output(
    "return_distribution_chart",
    "figure"
    ),

    Output(
    "volatility_chart",
    "figure"
    ),

    Output(
    "indexed_performance_chart",
    "figure"
    ),

    Output(
    "volume_trend_chart",
    "figure"
    ),
    
    Output(
    "average_volume_chart",
    "figure"
    ),

    Output(
    "volume_extremes_chart",
    "figure"
    ),

    Output(
    "volume_price_relationship_chart",
    "figure"
    ),

    Input(
        "stock_dropdown",
        "value"
    ),

    Input(
    "comparison_dropdown",
    "value"
    ),

    Input(
    "year_dropdown",
    "value"
    )
)

def update_closing_price_chart(
    selected_symbols, 
    comparison_symbols,
    selected_years
):

    filtered_df = df[
    (df['symbol'].isin(selected_symbols))
    &
    (df['year'].isin(selected_years))
    ]
    
    comparison_df = df[
    (df['symbol'].isin(comparison_symbols))
    &
    (df['year'].isin(selected_years))
    ]
    
    total_symbols = str(
        filtered_df['symbol'].nunique()
    )

    total_records = f"{len(filtered_df):,}"

    if filtered_df.empty:
        date_range = "No Data"
        avg_close = "$0.00"
    else:
        date_range = (
        f"{min(selected_years)}-{max(selected_years)}"
        )

        avg_close = (
        f"${filtered_df['close'].mean():,.2f}"
        )


    fig = px.line(
        comparison_df,
        x='date',
        y='close',
        color='symbol',
        title='Closing Price Trends'
    )

    fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Date',
        yaxis_title='Closing Price ($)'
    )

    ohlc_summary = (
        comparison_df
        .groupby('symbol')
        [['open', 'high', 'low', 'close']]
        .mean()
        .reset_index()
    )

    ohlc_fig = px.bar(
        ohlc_summary,
         x='symbol',
        y=['open', 'high', 'low', 'close'],
        barmode='group',
         title='Average Open, High, Low and Close Prices'
    )

    ohlc_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Stock Symbol',
        yaxis_title='Average Price ($)'
    )

    price_movement_fig = px.line(
        comparison_df,
        x='date',
        y='daily_price_change',
        color='symbol',
        title='Daily Price Movements'
    )

    price_movement_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Date',
        yaxis_title='Daily Price Change ($)'
    )
    price_movement_fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="black"
    )

    ma20_fig = px.line(
        comparison_df,
        x='date',
        y='ma_20',
        color='symbol',
        title='20-Day Moving Average Trends'
    )

    ma20_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Date',
        yaxis_title='20-Day Moving Average ($)'
    )

    ma50_fig = px.line(
        comparison_df,
        x='date',
        y='ma_50',
        color='symbol',
        title='50-Day Moving Average Trends'
    )
    
    ma50_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Date',
        yaxis_title='50-Day Moving Average ($)'
    )
    daily_return_fig = px.line(
        comparison_df,
        x='date',
        y='daily_return_pct',
        color='symbol',
        title='Daily Percentage Returns'
    )

    daily_return_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Date',
        yaxis_title='Daily Return (%)'
    )
    daily_return_fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="black"
    )

    avg_returns = (
        comparison_df
        .groupby('symbol')['daily_return_pct']
        .mean()
        .reset_index()
    )

    avg_return_fig = px.bar(
        avg_returns,
        x='symbol',
        y='daily_return_pct',
        color='daily_return_pct',
        text='daily_return_pct',
        title='Average Daily Returns'
    )

    avg_return_fig.update_traces(
        texttemplate='%{text:.3f}%',
        textposition='outside'
    )

    avg_return_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Stock Symbol',
        yaxis_title='Average Daily Return (%)'
    )

    return_distribution_fig = px.histogram(
        comparison_df,
        x='daily_return_pct',
        color='symbol',
        nbins=50,
        title='Distribution of Daily Returns'
    )

    return_distribution_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Daily Return (%)',
        yaxis_title='Count'
    )

    volatility = (
        comparison_df
        .groupby('symbol')['daily_return_pct']
        .std()
        .reset_index(name='volatility')
    )
    volatility_fig = px.bar(
        volatility,
        x='symbol',
        y='volatility',
        color='volatility',
        text='volatility',
        title='Historical Volatility'
    )

    volatility_fig.update_traces(
        texttemplate='%{text:.2f}',
        textposition='outside'
    )

    volatility_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Stock Symbol',
        yaxis_title='Volatility (%)'
    )

    indexed_df = comparison_df.copy()
    indexed_df['indexed_price'] = (
        indexed_df.groupby('symbol')['close']
        .transform(
            lambda x: (x / x.iloc[0]) * 100
        )
    )

    indexed_fig = px.line(
        indexed_df,
        x='date',
        y='indexed_price',
        color='symbol',
        title='Indexed Performance Comparison (Base = 100)'
    )

    indexed_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Date',
        yaxis_title='Indexed Value'
    )


    volume_trend_fig = px.line(
        comparison_df,
        x='date',
        y='volume',
        color='symbol',
        title='Trading Volume Trends'
    )

    volume_trend_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Date',
        yaxis_title='Volume'
    )

    avg_volume = (
        comparison_df
        .groupby('symbol')['volume']
        .mean()
        .reset_index()
    )

    avg_volume['volume_millions'] = (
        avg_volume['volume'] / 1_000_000
    )

    average_volume_fig = px.bar(
        avg_volume,
        x='symbol',
        y='volume_millions',
        color='volume_millions',
        text='volume_millions',
        title='Average Trading Volume'
    )

    average_volume_fig.update_traces(
        texttemplate='%{text:.1f}M',
        textposition='outside'
    )

    average_volume_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Stock Symbol',
        yaxis_title='Average Volume (Millions of Shares)'
    )

    volume_extremes = (
        comparison_df
        .groupby('symbol')['volume']
        .agg(
            highest_volume='max',
            lowest_volume='min'
        )
        .reset_index()
    )
    volume_extremes_fig = px.bar(
        volume_extremes,
        x='symbol',
        y=['highest_volume', 'lowest_volume'],
        barmode='group',
        title='Highest and Lowest Volume Observations'
    )

    volume_extremes_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Stock Symbol',
        yaxis_title='Volume'
    )

    volume_price_fig = px.scatter(
        comparison_df,
        x='volume',
        y='daily_price_change',
        color='symbol',
        title='Relationship Between Volume and Daily Price Movement',
        opacity=0.7
    )

    volume_price_fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        xaxis_title='Volume',
        yaxis_title='Daily Price Change ($)'
    )

    return (
        total_symbols,
        total_records,
        date_range,
        avg_close,

        fig, 
        ohlc_fig, 
        price_movement_fig,
        ma20_fig,
        ma50_fig,

        daily_return_fig,
        avg_return_fig,
        return_distribution_fig,
        volatility_fig,
        indexed_fig,

        volume_trend_fig,
        average_volume_fig,
        volume_extremes_fig,
        volume_price_fig
    )



if __name__ == "__main__":
    app.run(debug=True)