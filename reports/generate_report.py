
import os

from reportlab.platypus import Image

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, PageBreak
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch

# Folder paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VISUALIZATION_DIR = os.path.abspath(
    os.path.join(BASE_DIR, "..", "visualizations")
)

# PDF file path
pdf = SimpleDocTemplate(
    os.path.join(BASE_DIR, "supermarket_sales_report.pdf"),
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=45,
    bottomMargin=45
)

styles = getSampleStyleSheet()
story = []

# Custom title style
title_style = ParagraphStyle(
    "CustomTitle",
    parent=styles["Title"],
    fontSize=22,
    alignment=TA_CENTER,
    textColor=colors.darkblue,
    spaceAfter=20
)

# Title
story.append(Paragraph(
    "Supermarket Sales Analysis",
    title_style
))

story.append(Paragraph(
    "Data Analysis Project Report",
    styles["Heading2"]
))
story.append(Spacer(1, 20))

# Project Overview
story.append(Paragraph("1. Project Overview", styles["Heading1"]))
story.append(Paragraph(
    "This project analyzes supermarket sales data using Python. "
    "The objective is to understand sales performance, customer "
    "behavior, product category performance and payment preferences.",
    styles["BodyText"]
))
story.append(Spacer(1, 15))

# Tools
story.append(Paragraph("2. Tools and Technologies", styles["Heading1"]))
story.append(Paragraph(
    "Python, Pandas, NumPy, Matplotlib, Seaborn and Jupyter Notebook.",
    styles["BodyText"]
))
story.append(Spacer(1, 15))

# Dataset
story.append(Paragraph("3. Dataset Information", styles["Heading1"]))

dataset = [
    ["Dataset Detail", "Value"],
    ["Total Records", "2000"],
    ["Total Columns", "14"],
    ["Missing Values", "0"],
    ["Duplicate Records", "0"],
    ["Total Transactions", "2000"]
]

table = Table(dataset, colWidths=[220, 220])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("PADDING", (0, 0), (-1, -1), 8),
]))
story.append(table)
story.append(Spacer(1, 15))

# Sales Analysis
story.append(Paragraph("4. Sales Analysis", styles["Heading1"]))

sales_data = [
    ["Metric", "Value"],
    ["Total Sales", "519,280.69"],
    ["Average Sales per Transaction", "259.64"],
    ["Total Transactions", "2,000"]
]

sales_table = Table(sales_data, colWidths=[220, 220])
sales_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("PADDING", (0, 0), (-1, -1), 8),
]))
story.append(sales_table)
story.append(Spacer(1, 15))

# Business Insights
story.append(Paragraph("5. Business Insights", styles["Heading1"]))

insights = [
    "Highest Sales Product Category: Health & Beauty",
    "Best Performing Branch: B",
    "Highest Sales City: Yangon",
    "Most Used Payment Method by Sales: Ewallet",
    "Highest Sales Customer Type: Member",
    "Highest Sales Gender by Revenue: Female",
    "Average Customer Rating: 6.96"
]

for item in insights:
    story.append(Paragraph("- " + item, styles["BodyText"]))
    story.append(Spacer(1, 5))

# Recommendations
story.append(Paragraph(
    "6. Business Recommendations",
    styles["Heading1"]
))

recommendations = [
    "Focus on high-performing product categories to maintain sales growth.",
    "Study successful branches and apply effective strategies to other branches.",
    "Use customer feedback to improve product and service quality.",
    "Monitor payment preferences and provide convenient payment options.",
    "Develop suitable marketing strategies for different customer groups."
]

for item in recommendations:
    story.append(Paragraph("- " + item, styles["BodyText"]))
    story.append(Spacer(1, 5))

# Data Visualizations
story.append(PageBreak())

story.append(Paragraph(
    "7. Data Visualizations",
    styles["Heading1"]
))

graph_files = [
    ("Product Category Sales", "product_category_sales.png"),
    ("Payment Method Distribution", "payment_method_analysis.png"),
    ("Branch-wise Sales", "branch_wise_sales.png"),
    ("Monthly Sales Trend", "monthly_sales_trend.png"),
    ("Correlation Heatmap", "correlation_heatmap.png"),
    ("Customer Rating Analysis", "customer_rating_analysis.png")
]

for index, (graph_title, filename) in enumerate(graph_files):

    graph_path = os.path.join(VISUALIZATION_DIR, filename)

    if not os.path.exists(graph_path):
        raise FileNotFoundError(
            f"Graph not found: {graph_path}"
        )

    story.append(Paragraph(graph_title, styles["Heading2"]))

    graph = Image(
        graph_path,
        width=450,
        height=220
    )

    story.append(graph)
    story.append(Spacer(1, 15))

    if index in [1, 3]:
        story.append(PageBreak())

# Conclusion
story.append(PageBreak())

story.append(Paragraph("8. Conclusion", styles["Heading1"]))
story.append(Paragraph(
    "This project used data analysis and visualization techniques "
    "to understand supermarket sales performance. The findings can "
    "help businesses understand customer behavior, monitor sales "
    "and make better business decisions.",
    styles["BodyText"]
))

# Generate PDF
pdf.build(story)

print("PDF Report Generated Successfully!")
print("PDF Location:", os.path.join(BASE_DIR, "supermarket_sales_report.pdf"))
