import dash
import dash_bootstrap_components as dbc
from dash import html, dcc, Output, Input
import pandas as pd
import plotly.express as px
from collections import Counter
from wordcloud import WordCloud
import base64
from io import BytesIO
import datetime

# Load CSV each time for live updates
def load_data():
    return pd.read_csv("youtube_trending_cleaned.csv")

# Word Cloud
def generate_wordcloud():
    df = load_data()
    text = " ".join(df["clean_title"].dropna())
    wc = WordCloud(width=1000, height=400, background_color='white', colormap='plasma').generate(text)
    buffer = BytesIO()
    wc.to_image().save(buffer, format="PNG")
    return base64.b64encode(buffer.getvalue()).decode()

# Top keywords
def get_top_keywords():
    df = load_data()
    words = " ".join(df["clean_title"].dropna()).split()
    common = Counter(words).most_common(15)
    return pd.DataFrame(common, columns=["Keyword", "Count"])

# Top hashtags
def get_top_hashtags():
    df = load_data()
    if "hashtags" in df.columns:
        tags = " ".join(df["hashtags"].dropna()).split()
        common = Counter(tags).most_common(10)
        return pd.DataFrame(common, columns=["Hashtag", "Count"])
    return pd.DataFrame(columns=["Hashtag", "Count"])

# Top emojis
def get_top_emojis():
    df = load_data()
    if "emojis" in df.columns:
        ems = "".join(df["emojis"].dropna())
        common = Counter(ems).most_common(10)
        return pd.DataFrame(common, columns=["Emoji", "Count"])
    return pd.DataFrame(columns=["Emoji", "Count"])

# App Init
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.DARKLY, dbc.themes.LUX])
server = app.server

# Layout
app.layout = dbc.Container([
    dbc.Row([
        dbc.Col(html.H1("📈 YouTube Trending Dashboard", 
                        className="text-center text-info mb-4 shadow-lg"),
                width=12)
    ]),

    dbc.Row([
        dbc.Col([
            dbc.RadioItems(
                id="theme-switch",
                options=[
                    {"label": "🌞 Light", "value": "LUX"},
                    {"label": "🌙 Dark", "value": "DARKLY"},
                ],
                value="DARKLY",
                inline=True,
                className="mb-4 btn-group",
                labelStyle={"margin": "0 10px"}
            )
        ])
    ]),

    html.P("Last Updated: ...", id="update-time", className="text-center text-secondary"),

    dbc.Row([
        dbc.Col([
            dbc.Card([
                html.H4("🔤 Top Keywords", className="card-title text-center mt-3"),
                dcc.Graph(id="keyword-graph")
            ], className="glass-card mb-4", style={"padding": "15px"})
        ])
    ]),

    dbc.Row([
        dbc.Col([
            dbc.Card([
                html.H4("☁️ Word Cloud", className="card-title text-center mt-3"),
                html.Img(id="wordcloud-img",
                         className="img-fluid mx-auto d-block zoom-on-hover",
                         style={"maxWidth": "100%", "height": "auto"})
            ], className="glass-card mb-4", style={"padding": "15px"})
        ])
    ]),

    dbc.Row([
        dbc.Col([
            dbc.Card([
                html.H5("🏷️ Top Hashtags", className="text-center mt-2"),
                dcc.Graph(id="hashtag-graph")
            ], className="glass-card", style={"padding": "15px"})
        ], md=6),

        dbc.Col([
            dbc.Card([
                html.H5("😍 Top Emojis", className="text-center mt-2"),
                dcc.Graph(id="emoji-graph")
            ], className="glass-card", style={"padding": "15px"})
        ], md=6)
    ]),

    # Live Refresh Interval
    dcc.Interval(id='interval-component', interval=600000, n_intervals=0)  # every 10 mins

], fluid=True)

# Callback
@app.callback(
    Output("keyword-graph", "figure"),
    Output("hashtag-graph", "figure"),
    Output("emoji-graph", "figure"),
    Output("wordcloud-img", "src"),
    Output("update-time", "children"),
    Input("interval-component", "n_intervals"),
    Input("theme-switch", "value")
)
def update_graphs(n, theme):
    df = load_data()
    keyword_df = get_top_keywords()
    hashtag_df = get_top_hashtags()
    emoji_df = get_top_emojis()

    fig1 = px.bar(keyword_df, x="Keyword", y="Count", title="Top Keywords", color="Count")
    fig2 = px.bar(hashtag_df, x="Hashtag", y="Count", title="Top Hashtags", color="Count")
    fig3 = px.bar(emoji_df, x="Emoji", y="Count", title="Top Emojis", color="Count")

    for fig in [fig1, fig2, fig3]:
        fig.update_layout(template="plotly_dark" if theme == "DARKLY" else "plotly_white")

    wordcloud = generate_wordcloud()
    timestamp = datetime.datetime.now().strftime("Last Updated: %Y-%m-%d %H:%M:%S")
    return fig1, fig2, fig3, f"data:image/png;base64,{wordcloud}", timestamp

# Styling (CSS inside index_string)
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <style>
            .glass-card {
                background: rgba(255, 255, 255, 0.1);
                border-radius: 15px;
                box-shadow: 0 8px 32px 0 rgba( 31, 38, 135, 0.37 );
                backdrop-filter: blur(6px);
                transition: transform 0.3s ease;
            }
            .glass-card:hover {
                transform: translateY(-6px);
            }
            .zoom-on-hover {
                transition: transform 0.5s ease-in-out;
            }
            .zoom-on-hover:hover {
                transform: scale(1.05);
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

# Run
if __name__ == "__main__":
    app.run(debug=True)
