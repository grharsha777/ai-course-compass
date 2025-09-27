import plotly.graph_objects as go

# Data for data sources contribution to recommendations
sources = ["User Behavior", "Course Content", "Review Sent", "Learning Path", "Market Trends"]
contribution = [35, 25, 20, 15, 5]

# Create pie chart with professional blue, teal, and complementary colors
fig = go.Figure(data=[go.Pie(
    labels=sources,
    values=contribution,
    textinfo='label+percent',
    textposition='inside',
    marker_colors=['#1E88E5', '#00ACC1', '#26A69A', '#004D40', '#607D8B']  # Professional blues and teals
)])

# Update layout
fig.update_layout(
    title='Data Sources for Recommendations',
    uniformtext_minsize=14, 
    uniformtext_mode='hide'
)

# Save both PNG and SVG
fig.write_image("data_sources_pie.png")
fig.write_image("data_sources_pie.svg", format="svg")