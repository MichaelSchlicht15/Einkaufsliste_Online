"""Downloads im Arbeitsspeicher, keine Formelzellen aus Eingaben."""
from io import BytesIO,StringIO
from decimal import Decimal
import csv,re
from flask import send_file


def clean(v):
    if not isinstance(v,str):return v
    return re.sub(r'[\x00-\x1f\x7f-\x9f\ufeff\u200b]',' ',v)


def csvwert(v):
    if isinstance(v,Decimal):return format(v,'f').replace('.',',')
    v=clean(v)
    if isinstance(v,str) and v.lstrip().startswith(('=','+','-','@','＝','＋','－','＠')):return "'"+v
    return v


def download(tab,typ):
    out=BytesIO()
    if typ=='csv':
        s=StringIO(newline='')
        csv.writer(s,delimiter=';',quoting=csv.QUOTE_ALL).writerows([csvwert(v) for v in row] for row in tab['Einkaufspositionen'])
        out.write(s.getvalue().encode('utf-8-sig'))
        mime='text/csv'
    else:
        from openpyxl import Workbook
        from openpyxl.styles import Font,PatternFill,Alignment
        from openpyxl.utils import get_column_letter
        from datetime import date
        wb=Workbook()
        wb.remove(wb.active)
        for name,rows in tab.items():
            ws=wb.create_sheet(name)
            ws.freeze_panes='A2'
            ws.sheet_view.showGridLines=False
            ws.sheet_properties.tabColor='F58B32'
            ws.row_dimensions[1].height=25
            lengths=[15]*len(rows[0])
            for i,row in enumerate(rows,1):
                for j,v in enumerate(row,1):
                    v=clean(v)
                    cell=ws.cell(i,j,v)
                    if isinstance(v,str):cell.data_type='s'
                    if isinstance(v,date):cell.number_format='DD.MM.YYYY'
                    if isinstance(v,Decimal):cell.number_format='#,##0.00##'
                    lengths[j-1]=min(55,max(lengths[j-1],len(str(v))+4))
                    if i==1:
                        cell.fill=PatternFill('solid',fgColor='24282E')
                        cell.font=Font(name='Calibri',bold=True,color='FFAE5B')
                    elif i%2==0:cell.fill=PatternFill('solid',fgColor='FFF3E7')
                    if isinstance(v,str) and len(v)>50:cell.alignment=Alignment(wrap_text=True)
            for j,width in enumerate(lengths,1):ws.column_dimensions[get_column_letter(j)].width=width
            if len(rows)>1:ws.auto_filter.ref=ws.dimensions
        wb.save(out)
        mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    out.seek(0)
    return send_file(out,as_attachment=True,download_name='Einkaufsliste_Auswertung.'+typ,mimetype=mime,etag=False,conditional=False)
