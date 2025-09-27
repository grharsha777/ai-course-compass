import plotly.graph_objects as go

# Data for NLP accuracy trend over time
months = ["Month 1", "Month 2", "Month 3", "Month 4", "Month 5", "Month 6"]
accuracy = [76, 79, 83, 87, 91, 94]

# Create line chart showing NLP model accuracy improvement
fig = go.Figure(data=go.Scatter(
    x=months,
    y=accuracy,
    mode='lines+markers',
    line=dict(color='#1FB8CD', width=4),
    marker=dict(color='#1FB8CD', size=10, line=dict(color='#0F7A8C', width=2)),
    text=[f'{acc}%' for acc in accuracy],
    textposition='top center',
    textfont=dict(size=12, color='#0F7A8C')
))

# Update layout with professional styling
fig.update_layout(
    title="NLP Model Accuracy Improvement Over Time",
    xaxis_title="Time Period",
    yaxis_title="Accuracy (%)",
    showlegend=False,
    plot_bgcolor='white',
    paper_bgcolor='white'
)

# Update axes with better formatting
fig.update_xaxes(
    gridcolor='lightgray',
    gridwidth=1
)

fig.update_yaxes(
    range=[70, 100], 
    tickformat='d',
    ticksuffix='%',
    gridcolor='lightgray',
    gridwidth=1
)

# Update traces for better visual appeal
fig.update_traces(cliponaxis=False)

# Add subtle background fill under the line
fig.add_trace(go.Scatter(
    x=months,
    y=accuracy,
    fill='tozeroy',
    fillcolor='rgba(31, 184, 205, 0.2)',
    line=dict(width=0),
    showlegend=False,
    hoverinfo='skip'
))

# Re-add the main line on top
fig.add_trace(go.Scatter(
    x=months,
    y=accuracy,
    mode='lines+markers',
    line=dict(color='#1FB8CD', width=4),
    marker=dict(color='#1FB8CD', size=10, line=dict(color='#0F7A8C', width=2)),
    text=[f'{acc}%' for acc in accuracy],
    textposition='top center',
    textfont=dict(size=12, color='#0F7A8C'),
    showlegend=False
))

# Save as PNG and SVG
fig.write_image("nlp_accuracy_trend.png")
fig.write_image("nlp_accuracy_trend.svg", format="svg")

fig.show()