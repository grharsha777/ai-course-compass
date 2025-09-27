import plotly.graph_objects as go
import json

# Data from the provided JSON
data = {
    "recommendation_accuracy": {
        "categories": ["Data Science", "Web Development", "AI/ML", "Cloud Computing", "Cybersecurity"], 
        "accuracy": [94, 89, 96, 87, 91]
    }
}

# Create bar chart
fig = go.Figure(data=[
    go.Bar(
        x=data["recommendation_accuracy"]["categories"],
        y=data["recommendation_accuracy"]["accuracy"],
        marker_color=['#1FB8CD', '#DB4545', '#2E8B57', '#5D878F', '#D2BA4C'],
        text=[f'{val}%' for val in data["recommendation_accuracy"]["accuracy"]],
        textposition='auto'
    )
])

# Update layout
fig.update_layout(
    title='AI Recommendation Accuracy by Category',
    xaxis_title='Category',
    yaxis_title='Accuracy (%)'
)

# Update traces
fig.update_traces(cliponaxis=False)

# Update y-axis to show percentage format
fig.update_yaxes(range=[80, 100], ticksuffix='%')

# Update x-axis labels to fit character limit
fig.update_xaxes(ticktext=['Data Sci', 'Web Dev', 'AI/ML', 'Cloud', 'Security'], 
                 tickvals=data["recommendation_accuracy"]["categories"])

# Save as PNG and SVG
fig.write_image("ai_accuracy_chart.png")
fig.write_image("ai_accuracy_chart.svg", format="svg")