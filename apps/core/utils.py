import csv
from django.http import HttpResponse
from openpyxl import Workbook
from reportlab.lib.pagesizes import letter, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def export_to_csv(filename, headers, rows):
    """
    Generates a CSV response.
    """
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{filename}.csv"'
    
    writer = csv.writer(response)
    writer.writerow(headers)
    for row in rows:
        writer.writerow([str(cell) if cell is not None else "" for cell in row])
        
    return response

def export_to_excel(filename, title, headers, rows):
    """
    Generates an Excel (.xlsx) response using openpyxl.
    """
    wb = Workbook()
    ws = wb.active
    ws.title = title[:30] # Excel tab title limit is 31 chars
    
    # Write header row
    ws.append(headers)
    
    # Write data rows
    for row in rows:
        ws.append([str(cell) if cell is not None else "" for cell in row])
        
    # Auto-adjust column widths
    for col in ws.columns:
        max_len = max(len(str(cell.value or '')) for cell in col)
        col_letter = col[0].column_letter
        ws.column_dimensions[col_letter].width = max(max_len + 3, 10)
        
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = f'attachment; filename="{filename}.xlsx"'
    wb.save(response)
    return response

def export_to_pdf(filename, title, headers, rows):
    """
    Generates a PDF response using reportlab.
    Uses landscape orientation to accommodate multi-column reports.
    """
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{filename}.pdf"'
    
    # Create the document template in landscape letter size
    doc = SimpleDocTemplate(
        response, 
        pagesize=landscape(letter), 
        rightMargin=30, 
        leftMargin=30, 
        topMargin=35, 
        bottomMargin=35
    )
    story = []
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        name='TitleStyle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=18,
        textColor=colors.HexColor('#2d3e94'), # MIT Mysore Blue
        spaceAfter=15
    )
    
    meta_style = ParagraphStyle(
        name='MetaStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9,
        textColor=colors.HexColor('#64748b'), # Slate 500
        spaceAfter=15
    )
    
    header_style = ParagraphStyle(
        name='HeaderStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        textColor=colors.white
    )
    
    cell_style = ParagraphStyle(
        name='CellStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        textColor=colors.HexColor('#1e293b') # Slate 800
    )
    
    # Add title and metadata (generation timestamp)
    story.append(Paragraph(title, title_style))
    gen_time_str = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    story.append(Paragraph(f"Generated on: {gen_time_str} | MIT Mysore SAMS Portal Reports", meta_style))
    story.append(Spacer(1, 5))
    
    # Wrap table data in Paragraphs to support text wrapping
    table_data = []
    
    # Header row
    header_row = [Paragraph(str(h), header_style) for h in headers]
    table_data.append(header_row)
    
    # Data rows
    for row in rows:
        row_data = [Paragraph(str(cell) if cell is not None else "", cell_style) for cell in row]
        table_data.append(row_data)
        
    # Calculate column widths to fit layout (landscape letter width is 792 points, margins 30+30=60, printable width 732)
    num_cols = len(headers)
    col_width = 732.0 / num_cols if num_cols > 0 else 100
    
    # Build Table
    t = Table(table_data, colWidths=[col_width] * num_cols)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#2d3e94')), # Header background
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,0), 8),
        ('TOPPADDING', (0,0), (-1,0), 8),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')), # Slate 200 border
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')]), # Alternating rows
        ('PADDING', (0,0), (-1,-1), 5),
    ]))
    
    story.append(t)
    doc.build(story)
    
    return response
import datetime
