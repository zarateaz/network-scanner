#!/usr/bin/env python3
"""
PDF Report Generator - Zarate AZ
Generador de reportes PDF profesionales para escaneos de red
Autor: zaratepkm.3@gmail.com
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch, cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Image, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from reportlab.graphics.shapes import Drawing, Rect, String
from reportlab.graphics.charts.piecharts import Pie
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics import renderPDF
import datetime
from typing import Dict, List, Any


class NumberedCanvas(canvas.Canvas):
    """Canvas personalizado con números de página y encabezado/pie"""
    
    def __init__(self, *args, **kwargs):
        canvas.Canvas.__init__(self, *args, **kwargs)
        self._saved_page_states = []
        
    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()
        
    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)
        
    def draw_page_decorations(self, page_count):
        """Dibuja encabezado y pie de página"""
        self.saveState()
        
        # Encabezado
        self.setStrokeColor(colors.HexColor('#1a237e'))
        self.setLineWidth(2)
        self.line(50, letter[1] - 40, letter[0] - 50, letter[1] - 40)
        
        # Logo/Título en encabezado
        self.setFont('Helvetica-Bold', 10)
        self.setFillColor(colors.HexColor('#1a237e'))
        self.drawString(60, letter[1] - 35, "NETWORK SCANNER REPORT")
        
        # Fecha
        self.setFont('Helvetica', 8)
        self.setFillColor(colors.HexColor('#666666'))
        self.drawRightString(
            letter[0] - 60, 
            letter[1] - 35,
            datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
        )
        
        # Pie de página
        self.setStrokeColor(colors.HexColor('#1a237e'))
        self.setLineWidth(2)
        self.line(50, 50, letter[0] - 50, 50)
        
        # Número de página
        self.setFont('Helvetica', 9)
        self.setFillColor(colors.HexColor('#333333'))
        page_text = f"Página {self._pageNumber} de {page_count}"
        self.drawCentredString(letter[0] / 2, 35, page_text)
        
        # Autor
        self.setFont('Helvetica-Oblique', 7)
        self.setFillColor(colors.HexColor('#666666'))
        self.drawString(60, 35, "Zarate AZ © 2025")
        self.drawRightString(letter[0] - 60, 35, "zaratepkm.3@gmail.com")
        
        self.restoreState()


class PDFReportGenerator:
    """Generador de reportes PDF profesionales"""
    
    def __init__(self, scan_results: Dict[str, Any]):
        """
        Inicializa el generador de reportes
        
        Args:
            scan_results: Diccionario con resultados del escaneo
        """
        self.results = scan_results
        self.styles = getSampleStyleSheet()
        self._create_custom_styles()
        
    def _create_custom_styles(self):
        """Crea estilos personalizados para el documento"""
        
        # Título principal
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=28,
            textColor=colors.HexColor('#1a237e'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        # Subtítulo
        self.styles.add(ParagraphStyle(
            name='CustomSubtitle',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#303f9f'),
            spaceAfter=20,
            spaceBefore=20,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        # Encabezado de sección
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.white,
            backColor=colors.HexColor('#1a237e'),
            spaceAfter=12,
            spaceBefore=12,
            leftIndent=10,
            fontName='Helvetica-Bold',
            borderPadding=8
        ))
        
        # Encabezado de host
        self.styles.add(ParagraphStyle(
            name='HostHeader',
            parent=self.styles['Heading3'],
            fontSize=12,
            textColor=colors.HexColor('#1a237e'),
            spaceAfter=8,
            spaceBefore=8,
            fontName='Helvetica-Bold',
            leftIndent=5,
            borderWidth=1,
            borderColor=colors.HexColor('#1a237e'),
            borderPadding=5
        ))
        
        # Texto de alerta
        self.styles.add(ParagraphStyle(
            name='Alert',
            parent=self.styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor('#d32f2f'),
            fontName='Helvetica-Bold'
        ))
        
        # Texto de éxito
        self.styles.add(ParagraphStyle(
            name='Success',
            parent=self.styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor('#388e3c'),
            fontName='Helvetica-Bold'
        ))
        
        # Info
        self.styles.add(ParagraphStyle(
            name='Info',
            parent=self.styles['Normal'],
            fontSize=9,
            textColor=colors.HexColor('#555555'),
            alignment=TA_JUSTIFY
        ))
    
    def generate_report(self, filename: str = "network_scan_report.pdf"):
        """
        Genera el reporte PDF completo
        
        Args:
            filename: Nombre del archivo PDF a generar
        """
        doc = SimpleDocTemplate(
            filename,
            pagesize=letter,
            rightMargin=0.75*inch,
            leftMargin=0.75*inch,
            topMargin=1*inch,
            bottomMargin=1*inch
        )
        
        story = []
        
        # Portada
        story.extend(self._create_cover_page())
        story.append(PageBreak())
        
        # Resumen ejecutivo
        story.extend(self._create_executive_summary())
        story.append(PageBreak())
        
        # Estadísticas y gráficos
        story.extend(self._create_statistics_section())
        story.append(PageBreak())
        
        # Detalles de hosts
        story.extend(self._create_hosts_detail())
        
        # Recomendaciones
        story.append(PageBreak())
        story.extend(self._create_recommendations())
        
        # Generar PDF con canvas personalizado
        doc.build(story, canvasmaker=NumberedCanvas)
    
    def _create_cover_page(self) -> List:
        """Crea la página de portada"""
        elements = []
        
        # Espaciado inicial
        elements.append(Spacer(1, 1.5*inch))
        
        # Título principal con diseño
        title_box = Drawing(400, 100)
        title_box.add(Rect(
            0, 0, 400, 100,
            fillColor=colors.HexColor('#1a237e'),
            strokeColor=colors.HexColor('#0d47a1'),
            strokeWidth=3
        ))
        title_box.add(String(
            200, 60,
            "NETWORK SECURITY",
            fontSize=24,
            fillColor=colors.white,
            textAnchor='middle',
            fontName='Helvetica-Bold'
        ))
        title_box.add(String(
            200, 35,
            "SCAN REPORT",
            fontSize=24,
            fillColor=colors.white,
            textAnchor='middle',
            fontName='Helvetica-Bold'
        ))
        elements.append(title_box)
        
        elements.append(Spacer(1, 0.5*inch))
        
        # Icono simulado (usando caracteres)
        icon_style = ParagraphStyle(
            name='Icon',
            fontSize=48,
            alignment=TA_CENTER,
            textColor=colors.HexColor('#303f9f')
        )
        elements.append(Paragraph("🔍", icon_style))
        elements.append(Spacer(1, 0.5*inch))
        
        # Información del escaneo
        scan_info = self.results.get('scan_info', {})
        target = scan_info.get('target', 'N/A')
        
        info_data = [
            ["Target escaneado:", target],
            ["Fecha de escaneo:", datetime.datetime.now().strftime("%d de %B, %Y")],
            ["Hora:", datetime.datetime.now().strftime("%H:%M:%S")],
            ["Generado por:", "Network Scanner - Zarate AZ"]
        ]
        
        info_table = Table(info_data, colWidths=[2.5*inch, 3*inch])
        info_table.setStyle(TableStyle([
            ('FONT', (0, 0), (0, -1), 'Helvetica-Bold', 11),
            ('FONT', (1, 0), (1, -1), 'Helvetica', 11),
            ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#1a237e')),
            ('TEXTCOLOR', (1, 0), (1, -1), colors.HexColor('#333333')),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LINEBELOW', (0, 0), (-1, -1), 0.5, colors.HexColor('#cccccc')),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ]))
        
        elements.append(info_table)
        elements.append(Spacer(1, 1*inch))
        
        # Pie de portada
        footer = Paragraph(
            "<b>Confidencial</b> - Este documento contiene información de seguridad",
            ParagraphStyle(
                name='CoverFooter',
                fontSize=9,
                alignment=TA_CENTER,
                textColor=colors.HexColor('#d32f2f'),
                fontName='Helvetica-Bold'
            )
        )
        elements.append(footer)
        
        contact = Paragraph(
            "zaratepkm.3@gmail.com | GitHub: zarate-az",
            ParagraphStyle(
                name='Contact',
                fontSize=10,
                alignment=TA_CENTER,
                textColor=colors.HexColor('#666666')
            )
        )
        elements.append(Spacer(1, 0.2*inch))
        elements.append(contact)
        
        return elements
    
    def _create_executive_summary(self) -> List:
        """Crea el resumen ejecutivo"""
        elements = []
        
        elements.append(Paragraph("RESUMEN EJECUTIVO", self.styles['SectionHeader']))
        elements.append(Spacer(1, 0.3*inch))
        
        summary = self.results.get('summary', {})
        
        # Descripción general
        intro_text = f"""
        Este reporte presenta los resultados del escaneo de seguridad de red realizado 
        en el objetivo <b>{self.results['scan_info'].get('target', 'N/A')}</b>. 
        El análisis identifica hosts activos, puertos abiertos, servicios en ejecución 
        y posibles vulnerabilidades en la infraestructura de red.
        """
        elements.append(Paragraph(intro_text, self.styles['Info']))
        elements.append(Spacer(1, 0.2*inch))
        
        # Tabla de resumen con colores
        summary_data = [
            ["MÉTRICA", "VALOR", "ESTADO"],
            ["Hosts Totales", str(summary.get('total_hosts', 0)), ""],
            ["Hosts Activos", str(summary.get('hosts_up', 0)), "✓"],
            ["Hosts Inactivos", str(summary.get('hosts_down', 0)), ""],
            ["Puertos Abiertos", str(summary.get('open_ports', 0)), "⚠"],
            ["Puertos Cerrados", str(summary.get('closed_ports', 0)), "✓"],
            ["Puertos Filtrados", str(summary.get('filtered_ports', 0)), "!"],
        ]
        
        summary_table = Table(summary_data, colWidths=[2.5*inch, 1.5*inch, 1*inch])
        summary_table.setStyle(TableStyle([
            # Encabezado
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a237e')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONT', (0, 0), (-1, 0), 'Helvetica-Bold', 11),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            
            # Contenido
            ('FONT', (0, 1), (0, -1), 'Helvetica-Bold', 10),
            ('FONT', (1, 1), (1, -1), 'Helvetica', 10),
            ('FONT', (2, 1), (2, -1), 'Helvetica-Bold', 12),
            ('ALIGN', (1, 1), (1, -1), 'CENTER'),
            ('ALIGN', (2, 1), (2, -1), 'CENTER'),
            
            # Colores alternados
            ('BACKGROUND', (0, 1), (-1, 1), colors.HexColor('#f5f5f5')),
            ('BACKGROUND', (0, 3), (-1, 3), colors.HexColor('#f5f5f5')),
            ('BACKGROUND', (0, 5), (-1, 5), colors.HexColor('#f5f5f5')),
            
            # Colores de estado
            ('TEXTCOLOR', (2, 2), (2, 2), colors.HexColor('#388e3c')),  # Activos
            ('TEXTCOLOR', (2, 4), (2, 4), colors.HexColor('#ff9800')),  # Abiertos
            ('TEXTCOLOR', (2, 5), (2, 5), colors.HexColor('#388e3c')),  # Cerrados
            ('TEXTCOLOR', (2, 6), (2, 6), colors.HexColor('#d32f2f')),  # Filtrados
            
            # Bordes
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cccccc')),
            ('LINEBELOW', (0, 0), (-1, 0), 2, colors.HexColor('#0d47a1')),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('TOPPADDING', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ]))
        
        elements.append(summary_table)
        elements.append(Spacer(1, 0.3*inch))
        
        # Nivel de riesgo
        open_ports = summary.get('open_ports', 0)
        if open_ports > 20:
            risk_level = "ALTO"
            risk_color = '#d32f2f'
            risk_icon = "⚠"
        elif open_ports > 10:
            risk_level = "MEDIO"
            risk_color = '#ff9800'
            risk_icon = "⚡"
        else:
            risk_level = "BAJO"
            risk_color = '#388e3c'
            risk_icon = "✓"
        
        risk_style = ParagraphStyle(
            name='Risk',
            fontSize=14,
            textColor=colors.HexColor(risk_color),
            fontName='Helvetica-Bold',
            alignment=TA_CENTER,
            borderWidth=2,
            borderColor=colors.HexColor(risk_color),
            borderPadding=10,
            backColor=colors.HexColor('#fafafa')
        )
        
        elements.append(Paragraph(
            f"{risk_icon} NIVEL DE RIESGO: {risk_level}",
            risk_style
        ))
        
        return elements
    
    def _create_statistics_section(self) -> List:
        """Crea la sección de estadísticas con gráficos"""
        elements = []
        
        elements.append(Paragraph("ANÁLISIS ESTADÍSTICO", self.styles['SectionHeader']))
        elements.append(Spacer(1, 0.2*inch))
        
        summary = self.results.get('summary', {})
        
        # Gráfico de pastel - Estados de hosts
        drawing = Drawing(250, 200)
        pie = Pie()
        pie.x = 50
        pie.y = 50
        pie.width = 150
        pie.height = 150
        
        hosts_up = summary.get('hosts_up', 0)
        hosts_down = summary.get('hosts_down', 0)
        
        pie.data = [hosts_up, hosts_down]
        pie.labels = ['Activos', 'Inactivos']
        pie.slices[0].fillColor = colors.HexColor('#388e3c')
        pie.slices[1].fillColor = colors.HexColor('#d32f2f')
        
        drawing.add(pie)
        elements.append(Paragraph("Estado de Hosts", self.styles['CustomSubtitle']))
        elements.append(drawing)
        elements.append(Spacer(1, 0.3*inch))
        
        # Gráfico de barras - Puertos
        drawing2 = Drawing(400, 200)
        bc = VerticalBarChart()
        bc.x = 50
        bc.y = 50
        bc.height = 125
        bc.width = 300
        
        open_ports = summary.get('open_ports', 0)
        closed_ports = summary.get('closed_ports', 0)
        filtered_ports = summary.get('filtered_ports', 0)
        
        bc.data = [[open_ports, closed_ports, filtered_ports]]
        bc.categoryAxis.categoryNames = ['Abiertos', 'Cerrados', 'Filtrados']
        bc.valueAxis.valueMin = 0
        bc.bars[0].fillColor = colors.HexColor('#ff9800')
        bc.bars[1].fillColor = colors.HexColor('#388e3c')
        bc.bars[2].fillColor = colors.HexColor('#d32f2f')
        
        drawing2.add(bc)
        elements.append(Paragraph("Distribución de Puertos", self.styles['CustomSubtitle']))
        elements.append(drawing2)
        
        return elements
    
    def _create_hosts_detail(self) -> List:
        """Crea la sección detallada de hosts"""
        elements = []
        
        elements.append(Paragraph("DETALLE DE HOSTS", self.styles['SectionHeader']))
        elements.append(Spacer(1, 0.2*inch))
        
        hosts = self.results.get('hosts', [])
        
        for i, host in enumerate(hosts, 1):
            if host['state'] != 'up':
                continue
            
            # Encabezado del host
            host_title = f"Host #{i}: {host['ip']}"
            if host.get('hostname'):
                host_title += f" ({host['hostname']})"
            
            elements.append(Paragraph(host_title, self.styles['HostHeader']))
            elements.append(Spacer(1, 0.1*inch))
            
            # Información básica del host
            host_info = []
            
            if host.get('mac_address'):
                host_info.append(["MAC Address:", host['mac_address']])
            
            if host.get('vendor'):
                host_info.append(["Fabricante:", host['vendor']])
            
            if host.get('os') and len(host['os']) > 0:
                os_name = host['os'][0]['name']
                os_accuracy = host['os'][0]['accuracy']
                host_info.append(["Sistema Operativo:", f"{os_name} ({os_accuracy}% confianza)"])
            
            if host_info:
                info_table = Table(host_info, colWidths=[2*inch, 4*inch])
                info_table.setStyle(TableStyle([
                    ('FONT', (0, 0), (0, -1), 'Helvetica-Bold', 9),
                    ('FONT', (1, 0), (1, -1), 'Helvetica', 9),
                    ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#1a237e')),
                    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                    ('TOPPADDING', (0, 0), (-1, -1), 4),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
                ]))
                elements.append(info_table)
                elements.append(Spacer(1, 0.15*inch))
            
            # Tabla de puertos
            if host.get('ports'):
                elements.append(Paragraph(
                    f"<b>Puertos Detectados ({len(host['ports'])} total):</b>",
                    self.styles['Info']
                ))
                elements.append(Spacer(1, 0.1*inch))
                
                port_data = [["Puerto", "Estado", "Servicio", "Versión"]]
                
                for port in host['ports'][:50]:  # Limitar a 50 puertos por host
                    service_info = port.get('service', 'unknown')
                    version_info = ""
                    
                    if port.get('product'):
                        version_info = port['product']
                        if port.get('version'):
                            version_info += f" {port['version']}"
                    
                    port_data.append([
                        str(port['port']),
                        port.get('state', 'unknown'),
                        service_info,
                        version_info[:40] if version_info else 'N/A'
                    ])
                
                port_table = Table(
                    port_data,
                    colWidths=[0.8*inch, 0.8*inch, 1.5*inch, 2.5*inch]
                )
                
                # Estilo de la tabla de puertos
                table_style = [
                    # Encabezado
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#303f9f')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                    ('FONT', (0, 0), (-1, 0), 'Helvetica-Bold', 9),
                    ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
                    
                    # Contenido
                    ('FONT', (0, 1), (-1, -1), 'Helvetica', 8),
                    ('ALIGN', (0, 1), (1, -1), 'CENTER'),
                    ('ALIGN', (2, 1), (-1, -1), 'LEFT'),
                    
                    # Bordes y padding
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                    ('TOPPADDING', (0, 0), (-1, -1), 6),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                ]
                
                # Colorear filas según estado del puerto
                for row_idx, port in enumerate(host['ports'][:50], 1):
                    if port.get('state') == 'open':
                        table_style.append(
                            ('BACKGROUND', (0, row_idx), (-1, row_idx), 
                             colors.HexColor('#fff3e0'))
                        )
                        table_style.append(
                            ('TEXTCOLOR', (1, row_idx), (1, row_idx), 
                             colors.HexColor('#ff9800'))
                        )
                    elif port.get('state') == 'closed':
                        table_style.append(
                            ('TEXTCOLOR', (1, row_idx), (1, row_idx), 
                             colors.HexColor('#388e3c'))
                        )
                
                port_table.setStyle(TableStyle(table_style))
                
                # Usar KeepTogether para evitar dividir tablas
                elements.append(KeepTogether([port_table]))
                
                if len(host['ports']) > 50:
                    elements.append(Spacer(1, 0.1*inch))
                    elements.append(Paragraph(
                        f"<i>... y {len(host['ports']) - 50} puertos más</i>",
                        self.styles['Info']
                    ))
            
            elements.append(Spacer(1, 0.3*inch))
            
            # Salto de página cada 3 hosts
            if i % 3 == 0 and i < len(hosts):
                elements.append(PageBreak())
        
        return elements
    
    def _create_recommendations(self) -> List:
        """Crea la sección de recomendaciones"""
        elements = []
        
        elements.append(Paragraph("RECOMENDACIONES DE SEGURIDAD", self.styles['SectionHeader']))
        elements.append(Spacer(1, 0.2*inch))
        
        summary = self.results.get('summary', {})
        open_ports = summary.get('open_ports', 0)
        
        recommendations = [
            {
                'title': '🔒 Minimizar Superficie de Ataque',
                'text': 'Cierre todos los puertos innecesarios y deshabilite servicios no utilizados. '
                        'Cada puerto abierto representa un potencial vector de ataque.'
            },
            {
                'title': '🔄 Actualizar Servicios',
                'text': 'Mantenga todos los servicios y aplicaciones actualizados con los últimos '
                        'parches de seguridad. Las vulnerabilidades conocidas son explotadas frecuentemente.'
            },
            {
                'title': '🛡️ Implementar Firewall',
                'text': 'Configure reglas de firewall estrictas para permitir solo el tráfico necesario. '
                        'Use listas blancas en lugar de listas negras cuando sea posible.'
            },
            {
                'title': '📊 Monitoreo Continuo',
                'text': 'Implemente herramientas de monitoreo de red para detectar actividades '
                        'sospechosas y posibles intentos de intrusión en tiempo real.'
            },
            {
                'title': '🔐 Autenticación Fuerte',
                'text': 'Use autenticación de múltiples factores (MFA) y contraseñas robustas '
                        'para todos los servicios accesibles desde la red.'
            },
        ]
        
        if open_ports > 20:
            recommendations.insert(0, {
                'title': '⚠️ ALTA PRIORIDAD: Reducir Puertos Expuestos',
                'text': f'Se detectaron {open_ports} puertos abiertos, lo cual es un número elevado. '
                        'Revise urgentemente cuáles son realmente necesarios y cierre los demás.'
            })
        
        for rec in recommendations:
            # Título de recomendación
            rec_title = Paragraph(rec['title'], ParagraphStyle(
                name='RecTitle',
                fontSize=11,
                textColor=colors.HexColor('#1a237e'),
                fontName='Helvetica-Bold',
                spaceAfter=6,
                leftIndent=10
            ))
            elements.append(rec_title)
            
            # Texto de recomendación
            rec_text = Paragraph(rec['text'], ParagraphStyle(
                name='RecText',
                fontSize=9,
                textColor=colors.HexColor('#555555'),
                leftIndent=25,
                rightIndent=10,
                spaceAfter=12,
                alignment=TA_JUSTIFY
            ))
            elements.append(rec_text)
        
        elements.append(Spacer(1, 0.3*inch))
        
        # Disclaimer
        disclaimer = Paragraph(
            "<b>Nota:</b> Este reporte es generado automáticamente con fines informativos. "
            "Se recomienda realizar un análisis manual adicional por parte de profesionales "
            "de seguridad certificados para una evaluación completa de la postura de seguridad.",
            ParagraphStyle(
                name='Disclaimer',
                fontSize=8,
                textColor=colors.HexColor('#666666'),
                alignment=TA_JUSTIFY,
                borderWidth=1,
                borderColor=colors.HexColor('#cccccc'),
                borderPadding=8,
                backColor=colors.HexColor('#fafafa')
            )
        )
        elements.append(disclaimer)
        
        return elements


if __name__ == "__main__":
    print("Este módulo debe ser importado por network_scanner.py")
    print("No ejecutar directamente.")
