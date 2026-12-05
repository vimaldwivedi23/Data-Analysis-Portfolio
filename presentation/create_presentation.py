from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

prs = Presentation()

# Slide 1: Title
slide = prs.slides.add_slide(prs.slide_layouts[0])
slide.shapes.title.text = "Data Analysis Portfolio"
slide.placeholders[1].text = "Five Real-World Data Analysis Projects\nBy Maharshi Dhar Dwivedi"

# Slide 2: Introduction
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Portfolio Overview"
slide.placeholders[1].text = (
    "This portfolio contains five data analysis projects.\n"
    "The projects demonstrate data cleaning, exploratory analysis, "
    "visualization and interpretation using Python."
)

# Slide 3: Project 1
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Project 1: Supermarket Sales Analysis"
slide.placeholders[1].text = (
    "• Retail sales analysis\n"
    "• Monthly sales trends\n"
    "• Branch and product category analysis\n"
    "• Customer ratings and payment methods"
)

# Slide 4: Project 2
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Project 2: Student Performance Analysis"
slide.placeholders[1].text = (
    "• Student performance analysis\n"
    "• Academic data exploration\n"
    "• Performance patterns and comparisons"
)

# Slide 5: Project 3
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Project 3: Weather Data Analysis"
slide.placeholders[1].text = (
    "• Weather data exploration\n"
    "• Numerical weather analysis\n"
    "• Weather patterns and trends"
)

# Slide 6: Project 4
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Project 4: Financial Analysis"
slide.placeholders[1].text = (
    "• Stock market data analysis\n"
    "• Portfolio returns\n"
    "• Risk and volatility analysis"
)

# Slide 7: Project 5
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Project 5: Social Media Analytics"
slide.placeholders[1].text = (
    "• Social media engagement metrics\n"
    "• User behaviour analysis\n"
    "• Content performance analysis\n"
    "• Platform comparisons"
)

# Slide 8: Tools
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Tools & Technologies"
slide.placeholders[1].text = (
    "• Python\n"
    "• Pandas and NumPy\n"
    "• Matplotlib and Seaborn\n"
    "• Jupyter Notebook\n"
    "• Exploratory Data Analysis"
)

# Slide 9: Thank You
slide = prs.slides.add_slide(prs.slide_layouts[6])
title = slide.shapes.add_textbox(
    Inches(1), Inches(2.5), Inches(8), Inches(1)
)
paragraph = title.text_frame.paragraphs[0]
paragraph.text = "Thank You!"
paragraph.font.size = Pt(36)
paragraph.font.bold = True
paragraph.font.color.rgb = RGBColor(31, 78, 121)

subtitle = slide.shapes.add_textbox(
    Inches(1), Inches(3.5), Inches(8), Inches(1)
)
subtitle.text_frame.text = "Maharshi Dhar Dwivedi | Data Analysis Portfolio"

# Save presentation
from pathlib import Path
prs.save(Path(__file__).resolve().parent / "Data_Analysis_Portfolio_Presentation.pptx")

print("PowerPoint presentation created successfully!")