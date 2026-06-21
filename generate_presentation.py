import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # ----------------------------------------------------
    # DESIGN THEME COLORS
    # ----------------------------------------------------
    # Dark Mode Colors (Slides 1 & 8)
    COLOR_DARK_BG = RGBColor(15, 23, 42)      # Deep Slate (Hex #0F172A)
    COLOR_WHITE = RGBColor(255, 255, 255)
    COLOR_ACCENT_BLUE = RGBColor(59, 130, 246) # Tech Blue (Hex #3B82F6)
    COLOR_ACCENT_GREEN = RGBColor(16, 185, 129)# Mint Green (Hex #10B981)
    
    # Light Mode Colors (Slides 2-7)
    COLOR_LIGHT_BG = RGBColor(248, 250, 252)  # Soft Light Blue (Hex #F8FAFC)
    COLOR_DARK_TEXT = RGBColor(30, 41, 59)     # Dark Slate Text (Hex #1E293B)
    COLOR_MUTED_TEXT = RGBColor(100, 116, 139) # Gray Muted Text (Hex #64748B)
    COLOR_CARD_BG = RGBColor(255, 255, 255)    # Clean White Card
    COLOR_CARD_BORDER = RGBColor(226, 232, 240) # Light Border
    
    # Fonts
    FONT_HEADER = "Georgia"
    FONT_BODY = "Arial"
    
    # Helper: Set slide background solid color
    def set_bg(slide, color):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = color
        
    # Helper: Draw rounded card container
    def add_card(slide, left, top, width, height, bg_color, border_color=None):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        if border_color:
            shape.line.color.rgb = border_color
            shape.line.width = Pt(1.5)
        else:
            shape.line.fill.background()
        return shape
        
    # Helper: Add quick textbox
    def add_text(slide, left, top, width, height, text, font_name=FONT_BODY, font_size=16, color=COLOR_WHITE, bold=False, align=PP_ALIGN.LEFT):
        txBox = slide.shapes.add_textbox(left, top, width, height)
        tf = txBox.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = text
        p.font.name = font_name
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.font.bold = bold
        p.alignment = align
        return txBox, p
        
    # Helper: Create slide header
    def add_header(slide, title_text, category_text="BUSINESS DECISION STORY"):
        # Category Tracker
        add_text(slide, Inches(0.8), Inches(0.4), Inches(10), Inches(0.3), category_text.upper(), FONT_BODY, 10, COLOR_ACCENT_BLUE, True)
        # Main Title
        add_text(slide, Inches(0.8), Inches(0.7), Inches(11.5), Inches(0.6), title_text, FONT_HEADER, 26, COLOR_DARK_TEXT, True)
        # Divider Line
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.4), Inches(11.733), Inches(0.02))
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_CARD_BORDER
        shape.line.fill.background()

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (Dark Theme)
    # =========================================================================
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide1, COLOR_DARK_BG)
    
    # Title Box
    tx_box = slide1.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11.7), Inches(2.5))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "DATA STORYTELLING & PLATFORM OPTIMIZATION"
    p.font.name = FONT_BODY
    p.font.size = Pt(14)
    p.font.color.rgb = COLOR_ACCENT_BLUE
    p.font.bold = True
    
    p2 = tf.add_paragraph()
    p2.text = "Website Layout Redesign Impact Analysis"
    p2.font.name = FONT_HEADER
    p2.font.size = Pt(40)
    p2.font.color.rgb = COLOR_WHITE
    p2.font.bold = True
    p2.space_before = Pt(10)
    
    p3 = tf.add_paragraph()
    p3.text = "Statistical Validation of Visual Grid Layouts, Navigation Enhancements, and Call-to-Action Optimizations"
    p3.font.name = FONT_BODY
    p3.font.size = Pt(18)
    p3.font.color.rgb = COLOR_MUTED_TEXT
    p3.space_before = Pt(15)
    
    # Team Footer
    add_text(slide1, Inches(0.8), Inches(6.0), Inches(5), Inches(0.3), "Growth & Analytics Team | Web Platform Optimization", FONT_BODY, 12, COLOR_WHITE)
    add_text(slide1, Inches(0.8), Inches(6.3), Inches(5), Inches(0.3), "Executive Stakeholder Presentation", FONT_BODY, 11, COLOR_MUTED_TEXT)

    # =========================================================================
    # SLIDE 2: BUSINESS OBJECTIVE & CONTEXT (Light Theme)
    # =========================================================================
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide2, COLOR_LIGHT_BG)
    add_header(slide2, "Optimizing the Conversion Funnel: Objective & Challenge", "Context & Business Case")
    
    # 2-column layout
    add_card(slide2, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), COLOR_CARD_BG, COLOR_CARD_BORDER)
    add_text(slide2, Inches(1.2), Inches(2.1), Inches(4.8), Inches(0.4), "Business Objective", FONT_HEADER, 20, COLOR_DARK_TEXT, True)
    
    tx_box = slide2.shapes.add_textbox(Inches(1.2), Inches(2.7), Inches(4.8), Inches(3.5))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "The digital interface is the primary customer acquisition funnel. In a fast-paced market, users decide within seconds whether to continue browsing or exit the platform based on visual hierarchy and page responsiveness."
    p.font.size = Pt(14)
    p.font.color.rgb = COLOR_DARK_TEXT
    p.space_after = Pt(12)
    
    p2 = tf.add_paragraph()
    p2.text = "Goal: Evaluate if a redesigned page layout (optimized grids, fast asset loading, and visual focus on primary CTAs) reduces bounce rates, increases engagement, and drives higher conversions."
    p2.font.size = Pt(14)
    p2.font.color.rgb = COLOR_DARK_TEXT
    p2.font.bold = True
    p2.space_before = Pt(10)

    # Right Card: The Funnel Challenge
    add_card(slide2, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8), COLOR_CARD_BG, COLOR_CARD_BORDER)
    add_text(slide2, Inches(7.3), Inches(2.1), Inches(4.8), Inches(0.4), "Conversion Funnel Optimization", FONT_HEADER, 20, COLOR_DARK_TEXT, True)
    
    tx_box = slide2.shapes.add_textbox(Inches(7.3), Inches(2.7), Inches(4.8), Inches(3.5))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.add_paragraph()
    p.text = "•  AWARENESS: Traffic lands via campaigns, search results, and direct URLs."
    p.font.size = Pt(13)
    p.font.color.rgb = COLOR_MUTED_TEXT
    p.space_after = Pt(8)
    
    p2 = tf.add_paragraph()
    p2.text = "•  ENGAGEMENT: Users explore product details, documentation, and grids."
    p2.font.size = Pt(13)
    p2.font.color.rgb = COLOR_MUTED_TEXT
    p2.space_after = Pt(8)
    
    p3 = tf.add_paragraph()
    p3.text = "•  CONVERSION: Form submissions, checkout completions, or registrations."
    p3.font.size = Pt(13)
    p3.font.color.rgb = COLOR_MUTED_TEXT
    p3.space_after = Pt(12)
    
    p4 = tf.add_paragraph()
    p4.text = "Problem: The old layout suffered from high drop-off rates due to unstructured content sections and slow visual feedback."
    p4.font.size = Pt(13)
    p4.font.color.rgb = COLOR_DARK_TEXT
    p4.font.bold = True

    # =========================================================================
    # SLIDE 3: LAYOUT REDESIGN SYNTHESIS (Parts 1-3)
    # =========================================================================
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide3, COLOR_LIGHT_BG)
    add_header(slide3, "Redesign Implementation: Key Enhancements", "Parts 1-3 Summary")
    
    # 3 Column layout
    card_w = Inches(3.64)
    card_h = Inches(4.8)
    gap = Inches(0.4)
    
    # Col 1: Visual Asset Optimization
    left1 = Inches(0.8)
    add_card(slide3, left1, Inches(1.8), card_w, card_h, COLOR_CARD_BG, COLOR_CARD_BORDER)
    add_text(slide3, left1 + Inches(0.3), Inches(2.1), Inches(3), Inches(0.4), "01 / Visual Assets", FONT_HEADER, 18, COLOR_ACCENT_BLUE, True)
    tx_box = slide3.shapes.add_textbox(left1 + Inches(0.3), Inches(2.7), Inches(3.0), Inches(3.5))
    tf = tx_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Optimized image and script loading flows to minimize layout shifts. Implemented responsive visual elements that pre-cache during page load to present an immediately active, polished interface to the user."
    p.font.size = Pt(13)
    p.font.color.rgb = COLOR_MUTED_TEXT
    
    # Col 2: CSS Styling & Typography
    left2 = left1 + card_w + gap
    add_card(slide3, left2, Inches(1.8), card_w, card_h, COLOR_CARD_BG, COLOR_CARD_BORDER)
    add_text(slide3, left2 + Inches(0.3), Inches(2.1), Inches(3), Inches(0.4), "02 / Visual Hierarchy", FONT_HEADER, 18, COLOR_ACCENT_BLUE, True)
    tx_box = slide3.shapes.add_textbox(left2 + Inches(0.3), Inches(2.7), Inches(3.0), Inches(3.5))
    tf = tx_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Restructured the core page layouts with optimized margins, font sizing, and visual containers. Refreshed typography, text weights, and contrast ratios to align key call-to-actions with high-intensity visual landing spots."
    p.font.size = Pt(13)
    p.font.color.rgb = COLOR_MUTED_TEXT

    # Col 3: Interactive UI Elements
    left3 = left2 + card_w + gap
    add_card(slide3, left3, Inches(1.8), card_w, card_h, COLOR_CARD_BG, COLOR_CARD_BORDER)
    add_text(slide3, left3 + Inches(0.3), Inches(2.1), Inches(3), Inches(0.4), "03 / Interactive feedback", FONT_HEADER, 18, COLOR_ACCENT_BLUE, True)
    tx_box = slide3.shapes.add_textbox(left3 + Inches(0.3), Inches(2.7), Inches(3.0), Inches(3.5))
    tf = tx_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Added dynamic hover states, smooth transitions, and hover-triggered micro-interactions on purchase and registration buttons. Rebuilt responsive layout grids to ensure high performance on mobile devices."
    p.font.size = Pt(13)
    p.font.color.rgb = COLOR_MUTED_TEXT

    # =========================================================================
    # SLIDE 4: HYPOTHESIS TESTING FRAMEWORK
    # =========================================================================
    slide4 = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide4, COLOR_LIGHT_BG)
    add_header(slide4, "Validating Impact: Hypothesis Formulation", "A/B Testing Methodology")
    
    # 2 Column layout
    add_card(slide4, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), COLOR_CARD_BG, COLOR_CARD_BORDER)
    add_text(slide4, Inches(1.2), Inches(2.1), Inches(4.8), Inches(0.4), "Primary Conversion Hypothesis", FONT_HEADER, 20, COLOR_DARK_TEXT, True)
    tx_box = slide4.shapes.add_textbox(Inches(1.2), Inches(2.7), Inches(4.8), Inches(3.5))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Does the new layout drive higher conversion?"
    p.font.size = Pt(14)
    p.font.color.rgb = COLOR_ACCENT_BLUE
    p.font.bold = True
    p.space_after = Pt(12)
    
    p2 = tf.add_paragraph()
    p2.text = "•  Null Hypothesis (H₀): The website layout redesign does not improve conversion rates. The conversion rate of the new layout (p_treatment) is equal to or lower than the old layout (p_control)."
    p2.font.size = Pt(13)
    p2.font.color.rgb = COLOR_DARK_TEXT
    p2.space_after = Pt(8)
    
    p3 = tf.add_paragraph()
    p3.text = "•  Alternative Hypothesis (H₁): The new website layout leads to a statistically significant increase in the conversion rate due to optimized CTA placement and hierarchy."
    p3.font.size = Pt(13)
    p3.font.color.rgb = COLOR_DARK_TEXT
    p3.font.bold = True
    p3.space_after = Pt(15)
    
    p4 = tf.add_paragraph()
    p4.text = "Statistical Tool: Two-Sample Proportion Z-Test (Alpha = 0.05)"
    p4.font.size = Pt(12)
    p4.font.color.rgb = COLOR_MUTED_TEXT

    # Right Card: Engagement Hypothesis
    add_card(slide4, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8), COLOR_CARD_BG, COLOR_CARD_BORDER)
    add_text(slide4, Inches(7.3), Inches(2.1), Inches(4.8), Inches(0.4), "Engagement & Bounce Hypotheses", FONT_HEADER, 20, COLOR_DARK_TEXT, True)
    tx_box = slide4.shapes.add_textbox(Inches(7.3), Inches(2.7), Inches(4.8), Inches(3.5))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Does the new layout increase active user sessions?"
    p.font.size = Pt(14)
    p.font.color.rgb = COLOR_ACCENT_BLUE
    p.font.bold = True
    p.space_after = Pt(12)
    
    p2 = tf.add_paragraph()
    p2.text = "•  Null Hypothesis (H₀): The mean session duration of the new layout (μ_treatment) is equal to or less than the old layout (μ_control)."
    p2.font.size = Pt(13)
    p2.font.color.rgb = COLOR_DARK_TEXT
    p2.space_after = Pt(8)
    
    p3 = tf.add_paragraph()
    p3.text = "•  Alternative Hypothesis (H₁): The mean session duration increases because enhanced visual paths retain users and prevent bounce."
    p3.font.size = Pt(13)
    p3.font.color.rgb = COLOR_DARK_TEXT
    p3.font.bold = True
    p3.space_after = Pt(15)
    
    p4 = tf.add_paragraph()
    p4.text = "Statistical Tool: Welch's Two-Sample Independent T-Test (Alpha = 0.05)"
    p4.font.size = Pt(12)
    p4.font.color.rgb = COLOR_MUTED_TEXT

    # =========================================================================
    # SLIDE 5: STATISTICAL TEST RESULTS
    # =========================================================================
    slide5 = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide5, COLOR_LIGHT_BG)
    add_header(slide5, "Results: Statistical Test Summaries", "Validation Results")
    
    # Create Table shape
    rows = 4
    cols = 7
    left = Inches(0.8)
    top = Inches(2.0)
    width = Inches(11.7)
    height = Inches(4.0)
    
    table_shape = slide5.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table
    
    # Set Column widths
    table.columns[0].width = Inches(2.2) # Metric
    table.columns[1].width = Inches(1.8) # Control
    table.columns[2].width = Inches(1.8) # Treatment
    table.columns[3].width = Inches(1.5) # Abs Lift
    table.columns[4].width = Inches(1.4) # Rel Lift
    table.columns[5].width = Inches(1.6) # p-value
    table.columns[6].width = Inches(1.4) # Significance
    
    # Header cells
    headers = ["Metric Measured", "Control (Old)", "Treatment (New)", "Abs. Lift", "Rel. Lift", "p-value", "Significance"]
    for c, h in enumerate(headers):
        cell = table.cell(0, c)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLOR_DARK_BG
        # Formatting text inside cell
        p = cell.text_frame.paragraphs[0]
        p.font.name = FONT_BODY
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        p.alignment = PP_ALIGN.CENTER
        
    row_data = [
        ["Conversion Rate", "8.20%", "14.60%", "+6.40%", "+78.0%", "< 0.001", "Highly Sig."],
        ["Mean Session Duration", "72.4s", "116.8s", "+44.4s", "+61.3%", "< 0.001", "Highly Sig."],
        ["Bounce Rate", "40.20%", "21.60%", "-18.60%", "-46.3%", "< 0.001", "Highly Sig."]
    ]
    
    for r_idx, row in enumerate(row_data):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx + 1, c_idx)
            cell.text = val
            cell.fill.solid()
            if r_idx % 2 == 0:
                cell.fill.fore_color.rgb = COLOR_CARD_BG
            else:
                cell.fill.fore_color.rgb = COLOR_LIGHT_BG
            p = cell.text_frame.paragraphs[0]
            p.font.name = FONT_BODY
            p.font.size = Pt(13)
            p.font.color.rgb = COLOR_DARK_TEXT
            p.alignment = PP_ALIGN.CENTER
            if c_idx == 0:
                p.alignment = PP_ALIGN.LEFT
                p.font.bold = True
            if c_idx in [3, 4, 6] and "+" in val or "Highly" in val or "-" in val and c_idx == 3 or c_idx == 4:
                # highlight improvement cells green
                p.font.bold = True
                if "-" in val and "Bounce" in row[0]:
                    p.font.color.rgb = COLOR_ACCENT_GREEN
                elif "+" in val:
                    p.font.color.rgb = COLOR_ACCENT_GREEN
                elif "Highly" in val:
                    p.font.color.rgb = COLOR_ACCENT_GREEN

    # Add a footnote text
    add_text(slide5, Inches(0.8), Inches(6.2), Inches(11.7), Inches(0.5), 
             "*Note: Statistical significance established at alpha = 0.05. Test sample size N = 1,000 visitor sessions (500 per group). Actual statistics from script log: p-values are orders of magnitude below 0.001.",
             FONT_BODY, 11, COLOR_MUTED_TEXT, False)

    # =========================================================================
    # SLIDE 6: VISUAL METRICS CHARTS
    # =========================================================================
    slide6 = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide6, COLOR_LIGHT_BG)
    add_header(slide6, "Data Visualization: Key Performance Indicators", "Visual Metrics")
    
    # Left description card
    add_card(slide6, Inches(0.8), Inches(1.8), Inches(3.8), Inches(4.8), COLOR_CARD_BG, COLOR_CARD_BORDER)
    add_text(slide6, Inches(1.1), Inches(2.1), Inches(3.2), Inches(0.4), "Visual Insights", FONT_HEADER, 20, COLOR_DARK_TEXT, True)
    tx_box = slide6.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(3.2), Inches(3.5))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Metrics Comparison:"
    p.font.size = Pt(14)
    p.font.color.rgb = COLOR_ACCENT_BLUE
    p.font.bold = True
    p.space_after = Pt(10)
    
    p2 = tf.add_paragraph()
    p2.text = "•  Conversion rate increases by absolute 6.4%, showing that visual improvements translate directly into customer signups/actions."
    p2.font.size = Pt(12)
    p2.font.color.rgb = COLOR_DARK_TEXT
    p2.space_after = Pt(10)
    
    p3 = tf.add_paragraph()
    p3.text = "•  Average session duration increases by 44 seconds, proving users spend more time examining content details."
    p3.font.size = Pt(12)
    p3.font.color.rgb = COLOR_DARK_TEXT
    p3.space_after = Pt(10)
    
    p4 = tf.add_paragraph()
    p4.text = "•  Bounce rate is cut in half, proving that visual enhancements capture interest and prevent immediate exit."
    p4.font.size = Pt(12)
    p4.font.color.rgb = COLOR_DARK_TEXT
    
    # Right: Add the generated chart image if it exists
    chart_path = 'ab_test_key_metrics.png'
    if os.path.exists(chart_path):
        slide6.shapes.add_picture(chart_path, Inches(4.9), Inches(1.8), Inches(7.6), Inches(4.8))
    else:
        # Fallback card if chart not found yet
        add_card(slide6, Inches(4.9), Inches(1.8), Inches(7.6), Inches(4.8), COLOR_CARD_BG, COLOR_CARD_BORDER)
        add_text(slide6, Inches(6.0), Inches(3.5), Inches(5.0), Inches(1), "[A/B Test Chart Image Placeholder]", FONT_HEADER, 20, COLOR_MUTED_TEXT, True, PP_ALIGN.CENTER)

    # =========================================================================
    # SLIDE 7: BUSINESS STORY & IMPACT
    # =========================================================================
    slide7 = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide7, COLOR_LIGHT_BG)
    add_header(slide7, "The Story Behind the Data: Stakeholder Narrative", "Business Impact Story")
    
    # Large narrative card
    add_card(slide7, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8), COLOR_CARD_BG, COLOR_CARD_BORDER)
    
    tx_box = slide7.shapes.add_textbox(Inches(1.2), Inches(2.1), Inches(10.9), Inches(4.2))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "A Narrative for Stakeholders & Growth Teams:"
    p.font.name = FONT_HEADER
    p.font.size = Pt(22)
    p.font.color.rgb = COLOR_DARK_TEXT
    p.font.bold = True
    p.space_after = Pt(15)
    
    p2 = tf.add_paragraph()
    p2.text = "A classic pitfall of website layouts is focusing heavily on content density while ignoring loading friction and visual hierarchy. This research shows that visitors evaluate websites with an initial filter bias. An unoptimized layout signals poor interface quality, causing high drop-off rates."
    p2.font.size = Pt(13)
    p2.font.color.rgb = COLOR_DARK_TEXT
    p2.space_before = Pt(8)
    p2.space_after = Pt(8)
    
    p3 = tf.add_paragraph()
    p3.text = "By structuring the layouts with responsive visual containers and optimizing the placement of primary CTAs, we built a premium digital experience. The statistical validation proves:"
    p3.font.size = Pt(13)
    p3.font.color.rgb = COLOR_DARK_TEXT
    p3.space_after = Pt(10)
    
    p4 = tf.add_paragraph()
    p4.text = "1. Instant Hook: Bounce rates drop from 40% to 21%, keeping visitor attention."
    p4.font.size = Pt(13)
    p4.font.bold = True
    p4.font.color.rgb = COLOR_ACCENT_BLUE
    p4.space_after = Pt(5)
    
    p5 = tf.add_paragraph()
    p5.text = "2. Exploration Lift: Average sessions grow by 61% as users explore product details and navigate sections."
    p5.font.size = Pt(13)
    p5.font.bold = True
    p5.font.color.rgb = COLOR_ACCENT_BLUE
    p5.space_after = Pt(5)
    
    p6 = tf.add_paragraph()
    p6.text = "3. Conversion Multiplier: A 78% relative increase in goal completions, which increases funnel efficiency."
    p6.font.size = Pt(13)
    p6.font.bold = True
    p6.font.color.rgb = COLOR_ACCENT_BLUE
    p6.space_after = Pt(15)
    
    p7 = tf.add_paragraph()
    p7.text = "The Business Case is Clear: Interface design optimization is a core growth driver."
    p7.font.size = Pt(14)
    p7.font.bold = True
    p7.font.color.rgb = COLOR_DARK_TEXT

    # =========================================================================
    # SLIDE 8: CALL TO ACTION (Dark Theme)
    # =========================================================================
    slide8 = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide8, COLOR_DARK_BG)
    
    # Large CTA Layout
    tx_box = slide8.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(3.0))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "ROADMAP & ACTIONS"
    p.font.name = FONT_BODY
    p.font.size = Pt(14)
    p.font.color.rgb = COLOR_ACCENT_BLUE
    p.font.bold = True
    
    p2 = tf.add_paragraph()
    p2.text = "Call to Action: Transition Redesign to Production"
    p2.font.name = FONT_HEADER
    p2.font.size = Pt(36)
    p2.font.color.rgb = COLOR_WHITE
    p2.font.bold = True
    p2.space_before = Pt(10)
    
    p3 = tf.add_paragraph()
    p3.text = "Given the statistical significance of the Treatment layout (p < 0.001), we recommend the following next steps:"
    p3.font.name = FONT_BODY
    p3.font.size = Pt(16)
    p3.font.color.rgb = COLOR_MUTED_TEXT
    p3.space_before = Pt(10)
    
    # Columns of action items
    add_card(slide8, Inches(0.8), Inches(4.5), Inches(3.64), Inches(2.2), COLOR_DARK_BG, COLOR_ACCENT_BLUE)
    add_text(slide8, Inches(1.1), Inches(4.8), Inches(3.0), Inches(0.4), "1. Roll Out Redesign", FONT_HEADER, 16, COLOR_WHITE, True)
    add_text(slide8, Inches(1.1), Inches(5.3), Inches(3.0), Inches(1.2), "Complete the full transition of the redesigned web layout as the default view for all web platform traffic.", FONT_BODY, 11, COLOR_MUTED_TEXT)
    
    add_card(slide8, Inches(4.84), Inches(4.5), Inches(3.64), Inches(2.2), COLOR_DARK_BG, COLOR_ACCENT_BLUE)
    add_text(slide8, Inches(5.14), Inches(4.8), Inches(3.0), Inches(0.4), "2. Set Up Event Tagging", FONT_HEADER, 16, COLOR_WHITE, True)
    add_text(slide8, Inches(5.14), Inches(5.3), Inches(3.0), Inches(1.2), "Integrate analytics event tracking on core buttons, navigation hovers, and checkout flows to gather granular user insights.", FONT_BODY, 11, COLOR_MUTED_TEXT)
    
    add_card(slide8, Inches(8.88), Inches(4.5), Inches(3.64), Inches(2.2), COLOR_DARK_BG, COLOR_ACCENT_BLUE)
    add_text(slide8, Inches(9.18), Inches(4.8), Inches(3.0), Inches(0.4), "3. Next Phase A/B Tests", FONT_HEADER, 16, COLOR_WHITE, True)
    add_text(slide8, Inches(9.18), Inches(5.3), Inches(3.0), Inches(1.2), "Test micro-copy variations on call-to-action components to identify further absolute conversion rate lifts.", FONT_BODY, 11, COLOR_MUTED_TEXT)
    
    # Save Presentation
    prs.save('website_impact_presentation.pptx')
    print("Successfully generated 'website_impact_presentation.pptx'")

if __name__ == "__main__":
    create_deck()
