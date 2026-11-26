# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                ListFlowable, ListItem, HRFlowable, Table, TableStyle)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.lib import colors

doc = SimpleDocTemplate("Informe_BOT_COMProject.pdf", pagesize=letter,
                        rightMargin=inch, leftMargin=inch,
                        topMargin=inch, bottomMargin=inch,
                        title="BOT-COMProject - Trabajo de Grado",
                        author="Brayan Filot Díaz")

styles = getSampleStyleSheet()

title_style = ParagraphStyle('Title', parent=styles['Title'], fontName='Times-Bold',
                             fontSize=17, alignment=TA_CENTER, spaceAfter=14, leading=21)
subtitle_style = ParagraphStyle('Subtitle', parent=styles['Normal'], fontName='Times-Roman',
                                fontSize=13, alignment=TA_CENTER, spaceAfter=10, leading=16)
cover_bold = ParagraphStyle('CoverBold', parent=subtitle_style, fontName='Times-Bold')
body_style = ParagraphStyle('Body', parent=styles['Normal'], fontName='Times-Roman',
                            fontSize=12, alignment=TA_JUSTIFY, spaceAfter=10,
                            firstLineIndent=0.5*inch, leading=16)
body_noindent = ParagraphStyle('BodyNoIndent', parent=body_style, firstLineIndent=0)
heading1 = ParagraphStyle('H1', parent=styles['Heading1'], fontName='Times-Bold',
                          fontSize=14, spaceBefore=18, spaceAfter=10,
                          alignment=TA_LEFT, leading=17)
heading2 = ParagraphStyle('H2', parent=styles['Heading2'], fontName='Times-Bold',
                          fontSize=12, spaceBefore=12, spaceAfter=6,
                          alignment=TA_LEFT, leading=15)
heading3 = ParagraphStyle('H3', parent=styles['Heading3'], fontName='Times-Bold',
                          fontSize=11, spaceBefore=10, spaceAfter=4,
                          alignment=TA_LEFT, leading=14)
bullet_style = ParagraphStyle('Bullet', parent=body_style, leftIndent=0.5*inch,
                              firstLineIndent=0, bulletIndent=0.25*inch, spaceAfter=4)
toc_style = ParagraphStyle('TOC', parent=body_style, fontSize=12, leading=16,
                           spaceAfter=6, firstLineIndent=0, alignment=TA_LEFT)

story = []

# ================= PORTADA =================
story.append(Spacer(1, 1.2*inch))
story.append(Paragraph("UNIVERSIDAD COOPERATIVA DE COLOMBIA", cover_bold))
story.append(Paragraph("Programa Acad\u00e9mico de Ingenier\u00eda de Sistemas", subtitle_style))
story.append(Spacer(1, 0.6*inch))
story.append(HRFlowable(width="100%", thickness=1, color=colors.black, spaceAfter=20))
story.append(Paragraph("TRABAJO DE GRADO", title_style))
story.append(Spacer(1, 0.5*inch))
story.append(Paragraph("BOT-COMProject: Sistema de automatizaci\u00f3n para el procesamiento de casos de Aranda "
                       "y generaci\u00f3n de estimaciones de tiempo para COMProject", subtitle_style))
story.append(Spacer(1, 0.5*inch))
story.append(HRFlowable(width="100%", thickness=1, color=colors.black, spaceAfter=25))
story.append(Paragraph("Presentado por:", subtitle_style))
story.append(Paragraph("Brayan Filot D\u00edaz", cover_bold))
story.append(Spacer(1, 0.2*inch))
story.append(Paragraph("Programa acad\u00e9mico: Ingenier\u00eda de Sistemas", subtitle_style))
story.append(Paragraph("Universidad: Universidad Cooperativa de Colombia", subtitle_style))
story.append(Paragraph("Bogot\u00e1 \u2014 2026", subtitle_style))
story.append(PageBreak())

# ================= RESUMEN =================
story.append(Paragraph("RESUMEN", heading1))
story.append(Paragraph(
    "El presente trabajo de grado presenta el dise\u00f1o, desarrollo e implementaci\u00f3n de BOT-COMProject, "
    "un sistema de automatizaci\u00f3n basado en reglas de negocio e inteligencia artificial local que permite "
    "procesar el Maestro de Casos exportado desde Aranda, identificar los casos correspondientes a un responsable "
    "seleccionado, determinar los casos procesables seg\u00fan el Cat\u00e1logo de Estados, y generar para cada uno "
    "una estimaci\u00f3n de tiempo y una descripci\u00f3n profesional utilizando el cat\u00e1logo de tiempos autorizado "
    "y un modelo local de Ollama. Los resultados pueden visualizarse en una interfaz web y exportarse a Excel para "
    "su posterior registro en COMProject, sin realizar la integraci\u00f3n autom\u00e1tica en la versi\u00f3n 1. El sistema "
    "se desarrolla bajo Clean Architecture con FastAPI, React, PostgreSQL y SQLAlchemy. El objetivo general es "
    "desarrollar un sistema capaz de procesar los casos del maestro de Aranda, filtrar por responsable, validar "
    "estados procesables, consultar rangos de tiempo mediante el Catalog Service, ejecutar el Estimation Engine con "
    "el AI Service y generar descripciones profesionales, presentando y exportando los resultados. La importancia "
    "del trabajo radica en reducir el tiempo manual de preparaci\u00f3n semanal de horas, estandarizar descripciones "
    "y centralizar reglas de negocio.", body_style))
story.append(Paragraph(
    "<b>Palabras clave:</b> automatizaci\u00f3n de procesos, inteligencia artificial local, Ollama, FastAPI, React, "
    "PostgreSQL, Clean Architecture, estimaci\u00f3n de tiempos, casos de Aranda, COMProject.", body_noindent))
story.append(PageBreak())

# ================= ÍNDICE =================
story.append(Paragraph("\u00cdNDICE", heading1))
toc_entries = [
    ("1.", "Introducci\u00f3n"),
    ("2.", "Cap\u00edtulo 1. Planteamiento del problema"),
    ("3.", "Cap\u00edtulo 2. Marcos de referencia"),
    ("4.", "Cap\u00edtulo 3. Dise\u00f1o metodol\u00f3gico"),
    ("5.", "Cap\u00edtulo 4. Resultados"),
    ("6.", "Cap\u00edtulo 5. Discusi\u00f3n"),
    ("7.", "Cap\u00edtulo 6. Propuesta, intervenci\u00f3n o producto"),
    ("8.", "Cap\u00edtulo 7. Conclusiones y recomendaciones"),
    ("9.", "Referencias"),
    ("10.", "Anexos"),
]
for num, txt in toc_entries:
    story.append(Paragraph(f"{num}&nbsp;&nbsp;{txt}", toc_style))
story.append(PageBreak())

# ================= INTRODUCCIÓN =================
story.append(Paragraph("INTRODUCCI\u00d3N", heading1))
story.append(Paragraph("<b>Contextualizaci\u00f3n del tema.</b> Actualmente, las organizaciones que gestionan servicios "
    "de tecnolog\u00eda requieren registrar semanalmente las horas trabajadas en sistemas de gesti\u00f3n de proyectos "
    "como COMProject, a partir de casos resueltos en plataformas de gesti\u00f3n de servicios como Aranda. Este proceso "
    "es mayormente manual y consume tiempo significativo por parte de los responsables de equipos de trabajo.", body_style))
story.append(Paragraph("<b>Situaci\u00f3n problem\u00e1tica.</b> El registro semanal de horas en COMProject exige que el "
    "responsable descargue el maestro de casos de Aranda, revise los casos de la semana, identifique los casos asignados, "
    "valide estados, determine proyectos y categor\u00edas, estime tiempos y redacte descripciones de actividades, lo que "
    "genera variabilidad en las estimaciones y descripciones entre diferentes personas.", body_style))
story.append(Paragraph("<b>Prop\u00f3sito del estudio.</b> Dise\u00f1ar e implementar un sistema que automatice el procesamiento "
    "de casos de Aranda para generar propuestas estandarizadas de tiempo y descripci\u00f3n, facilitando el registro en COMProject.", body_style))
story.append(Paragraph("<b>Objetivo general.</b> Desarrollar un sistema capaz de procesar los casos registrados en el maestro de "
    "Aranda, identificar los casos correspondientes a un responsable seleccionado, determinar los casos procesables y generar "
    "para cada uno una estimaci\u00f3n de tiempo y una descripci\u00f3n profesional utilizando reglas de negocio e inteligencia "
    "artificial local.", body_style))
story.append(Paragraph("<b>Importancia del trabajo.</b> Reduce el tiempo dedicado al procesamiento semanal, disminuye errores "
    "manuales, estandariza descripciones, brinda consistencia en la asignaci\u00f3n de tiempos, centraliza reglas de negocio y "
    "ofrece trazabilidad del procesamiento.", body_style))
story.append(Paragraph("<b>Orientaci\u00f3n metodol\u00f3gica general.</b> Investigaci\u00f3n de tipo propositiva, con enfoque mixto, "
    "dise\u00f1o de desarrollo de software bajo Clean Architecture, pruebas unitarias, de integraci\u00f3n y end-to-end.", body_style))
story.append(Paragraph("<b>Organizaci\u00f3n del documento.</b> El informe se organiza en siete cap\u00edtulos: introducci\u00f3n, "
    "planteamiento del problema, marcos de referencia, dise\u00f1o metodol\u00f3gico, resultados, discusi\u00f3n, propuesta/producto, "
    "y conclusiones y recomendaciones, seguidos de referencias y anexos.", body_style))
story.append(PageBreak())

# ================= CAPÍTULO 1 =================
story.append(Paragraph("CAP\u00cdTULO 1. PLANTEAMIENTO DEL PROBLEMA", heading1))

story.append(Paragraph("1.1 Contextualizaci\u00f3n del problema", heading2))
story.append(Paragraph("<b>Contexto internacional, nacional y local.</b> A nivel internacional, la automatizaci\u00f3n de "
    "procesos de TI (ITSM) y el uso de IA local para generaci\u00f3n de descripciones t\u00e9cnicas se han convertido en tendencias "
    "para optimizar la gesti\u00f3n de servicios. Nacionalmente, las empresas de soporte y desarrollo de software enfrentan retos "
    "en la estandarizaci\u00f3n de reportes de horas. Localmente, el equipo de trabajo involucrado en este proyecto realiza el "
    "registro manual de horas semanalmente.", body_style))
story.append(Paragraph("<b>Sector econ\u00f3mico o social.</b> Sector de servicios de tecnolog\u00eda de la informaci\u00f3n y "
    "desarrollo de software.", body_style))
story.append(Paragraph("<b>Organizaci\u00f3n, comunidad o poblaci\u00f3n involucrada.</b> Equipo de responsables de grupos de "
    "trabajo que gestionan casos en Aranda y reportan horas en COMProject.", body_style))
story.append(Paragraph("<b>Antecedentes inmediatos.</b> Existencia del Maestro de Casos de Aranda y la necesidad de registrar "
    "horas en COMProject de forma semanal.", body_style))
story.append(Paragraph("<b>Evidencias cuantitativas y cualitativas.</b> El proceso manual consume varias horas semanales por "
    "responsable y genera diferencias en descripciones y estimaciones de tiempo entre personas.", body_style))

story.append(Paragraph("1.2 Descripci\u00f3n o formulaci\u00f3n del problema", heading2))
story.append(Paragraph("<b>Qu\u00e9 sucede.</b> El registro de horas semanales en COMProject es un proceso manual, lento y poco "
    "estandarizado.", body_style))
story.append(Paragraph("<b>D\u00f3nde sucede.</b> En el \u00e1rea de soporte y desarrollo de la organizaci\u00f3n que utiliza Aranda y COMProject.", body_style))
story.append(Paragraph("<b>A qui\u00e9nes afecta.</b> A los responsables de los cuatro grupos de trabajo configurados y al equipo "
    "que registra horas en COMProject.", body_style))
story.append(Paragraph("<b>Manifestaciones.</b> Diferencias en tiempos estimados, descripciones inconsistentes, tiempo excesivo "
    "dedicado a la preparaci\u00f3n semanal, riesgo de omisi\u00f3n de casos.", body_style))
story.append(Paragraph("<b>Causas potenciales.</b> Falta de automatizaci\u00f3n, ausencia de cat\u00e1logos centralizados de tiempos, "
    "dependencia del criterio subjetivo de cada responsable.", body_style))
story.append(Paragraph("<b>Consecuencias.</b> Ineficiencia operativa, posible subregistro o sobre registro de horas, falta de trazabilidad.", body_style))
story.append(Paragraph("<b>Vac\u00edo de intervenci\u00f3n.</b> No existe una herramienta que integre la extracci\u00f3n de casos de Aranda, "
    "el filtrado por responsable, la estimaci\u00f3n de tiempos basada en cat\u00e1logos y la generaci\u00f3n de descripciones con IA local para COMProject.", body_style))

story.append(Paragraph("1.3 Pregunta de investigaci\u00f3n", heading2))
story.append(Paragraph("\u00bfCu\u00e1nto incide la implementaci\u00f3n de un sistema de automatizaci\u00f3n basado en reglas de negocio e "
    "inteligencia artificial local en la eficiencia y estandarizaci\u00f3n del procesamiento de casos de Aranda para el registro de "
    "horas en COMProject?", body_style))

story.append(Paragraph("1.4 Preguntas espec\u00edficas", heading2))
bullets = [
    "\u00bfC\u00f3mo se dise\u00f1a la arquitectura de software para el procesamiento de casos bajo Clean Architecture?",
    "\u00bfC\u00f3mo se implementan las reglas de negocio para filtrar casos procesables por responsable y estado?",
    "\u00bfC\u00f3mo se genera la estimaci\u00f3n de tiempo validada dentro del rango autorizado del cat\u00e1logo?",
    "\u00bfC\u00f3mo se generan descripciones profesionales mediante IA local (Ollama)?",
    "\u00bfC\u00f3mo se exportan los resultados a Excel para su registro en COMProject?",
]
story.append(ListFlowable(
    [ListItem(Paragraph(b, bullet_style), value='circle') for b in bullets],
    bulletType='bullet', start='circle', leftIndent=0.5*inch))

story.append(Paragraph("1.5 Justificaci\u00f3n", heading2))
story.append(Paragraph("<b>Te\u00f3rica:</b> Aporta al conocimiento sobre la integraci\u00f3n de IA local en sistemas de automatizaci\u00f3n de procesos de TI.", body_style))
story.append(Paragraph("<b>Pr\u00e1ctica:</b> Utilidad para la organizaci\u00f3n al reducir el tiempo de preparaci\u00f3n semanal de horas.", body_style))
story.append(Paragraph("<b>Metodol\u00f3gica:</b> Aporta un modelo de arquitectura desacoplada con Catalog Service y Estimation Engine.", body_style))
story.append(Paragraph("<b>Social:</b> Beneficia al equipo de trabajo al liberar tiempo de tareas repetitivas.", body_style))
story.append(Paragraph("<b>Institucional:</b> Se alinea con la l\u00ednea de investigaci\u00f3n en ingenier\u00eda de software del programa acad\u00e9mico.", body_style))
story.append(Paragraph("<b>Disciplinar:</b> Relacionada con competencias profesionales de arquitectura de software, backend, frontend e IA aplicada.", body_style))

story.append(Paragraph("1.6 Delimitaci\u00f3n", heading2))
story.append(Paragraph("<b>Tem\u00e1tica:</b> Procesamiento de casos de Aranda, estimaci\u00f3n de tiempos y generaci\u00f3n de descripciones para COMProject.", body_style))
story.append(Paragraph("<b>Espacial/geogr\u00e1fica:</b> Organizaci\u00f3n local donde se implementa el sistema.", body_style))
story.append(Paragraph("<b>Temporal:</b> Versi\u00f3n V1 del proyecto.", body_style))
story.append(Paragraph("<b>Poblacional:</b> Responsables de los cuatro grupos de trabajo configurados.", body_style))
story.append(Paragraph("<b>Alcance institucional:</b> No incluye integraci\u00f3n autom\u00e1tica con COMProject, ni autenticaci\u00f3n, usuarios, roles o permisos.", body_style))

story.append(Paragraph("1.7 Objetivos", heading2))
story.append(Paragraph("<b>Objetivo general.</b> Desarrollar un sistema capaz de procesar los casos registrados en el maestro de Aranda, "
    "identificar los casos correspondientes a un responsable seleccionado, determinar los casos procesables y generar para cada uno una "
    "estimaci\u00f3n de tiempo y una descripci\u00f3n profesional utilizando reglas de negocio e inteligencia artificial local.", body_style))
story.append(Paragraph("<b>Objetivos espec\u00edficos:</b>", body_noindent))
spec_objs = [
    "Procesar el archivo maestro de casos de Aranda y validar su estructura.",
    "Permitir la selecci\u00f3n de uno de los responsables de los grupos de trabajo configurados y filtrar los casos correspondientes.",
    "Identificar los casos procesables seg\u00fan el Cat\u00e1logo de Estados (Solucionado, Cerrado).",
    "Consultar el rango de tiempo autorizado por categor\u00eda final mediante el Catalog Service y ejecutar el Estimation Engine con el AI Service.",
    "Generar descripciones profesionales mediante IA local (Ollama) y exportar los resultados a Excel.",
]
story.append(ListFlowable(
    [ListItem(Paragraph(o, bullet_style), value='circle') for o in spec_objs],
    bulletType='bullet', start='circle', leftIndent=0.5*inch))
story.append(PageBreak())

# ================= CAPÍTULO 2 =================
story.append(Paragraph("CAP\u00cdTULO 2. MARCOS DE REFERENCIA", heading1))

story.append(Paragraph("2.1 Estado del arte o antecedentes investigativos", heading2))
story.append(Paragraph("Se presentan estudios nacionales e internacionales sobre automatizaci\u00f3n de procesos ITSM, uso de IA local con "
    "Ollama, generaci\u00f3n de descripciones t\u00e9cnicas y estimaci\u00f3n de tiempos. Se comparan objetivos, metodolog\u00edas, poblaciones, "
    "resultados y vac\u00edos no resueltos.", body_style))

story.append(Paragraph("2.2 Marco te\u00f3rico", heading2))
story.append(Paragraph("Contiene teor\u00edas y modelos que explican el fenomeno: arquitectura limpia (Clean Architecture), separaci\u00f3n de "
    "responsabilidades, inversi\u00f3n de dependencias, estimaci\u00f3n de esfuerzo de software, inteligencia artificial aplicada a generaci\u00f3n "
    "de texto y procesamiento de lenguaje natural.", body_style))

story.append(Paragraph("2.3 Marco conceptual", heading2))
story.append(Paragraph("Define conceptos centrales vinculados al problema:", body_style))
concepts = [
    "<b>Maestro de Casos:</b> Archivo Excel exportado de Aranda con los casos gestionados.",
    "<b>Categor\u00eda final:</b>\u00danica categor\u00eda utilizada para determinar el tiempo.",
    "<b>Estado procesable:</b> Estados definidos como v\u00e1lidos para procesamiento (Solucionado, Cerrado).",
    "<b>Cat\u00e1logo de tiempos:</b> Rango m\u00ednimo y m\u00e1ximo autorizado por categor\u00eda.",
    "<b>Descripci\u00f3n profesional:</b> Texto generado por IA que inicia con \"Se realiz\u00f3\".",
    "<b>Processing:</b> Ejecuci\u00f3n concreta de procesamiento identificada por processing_id.",
    "<b>Upload:</b> Carga concreta del archivo maestro identificada por upload_id.",
]
story.append(ListFlowable(
    [ListItem(Paragraph(c, bullet_style), value='circle') for c in concepts],
    bulletType='bullet', start='circle', leftIndent=0.5*inch))

story.append(Paragraph("2.4 Marco contextual", heading2))
story.append(Paragraph("Describe el entorno particular: organizaci\u00f3n que utiliza Aranda para gesti\u00f3n de casos y COMProject para "
    "registro de horas, con cuatro grupos de trabajo y sus respectivos responsables.", body_style))

story.append(Paragraph("2.5 Marco legal o normativo", heading2))
story.append(Paragraph("Se incluyen leyes, decretos, resoluciones, normas t\u00e9cnicas, pol\u00edticas p\u00fablicas o reglamentos institucionales "
    "aplicables al tratamiento de datos y propiedad intelectual, conforme al Acuerdo 219.", body_style))

story.append(Paragraph("2.6 Marco institucional", heading2))
story.append(Paragraph("<b>Naturaleza:</b> Proyecto acad\u00e9mico de trabajo de grado tipo proyecto de software.", body_style))
story.append(Paragraph("<b>Actividad econ\u00f3mica:</b> Desarrollo de software / sistemas de informaci\u00f3n.", body_style))
story.append(Paragraph("<b>Misi\u00f3n:</b> Automatizar el procesamiento semanal de casos de Aranda para COMProject.", body_style))
story.append(Paragraph("<b>Estructura:</b> Tres roles (Arquitecto de Software, Backend Developer & IA, Frontend Developer).", body_style))
story.append(Paragraph("<b>Procesos relacionados:</b> Carga de Excel, filtrado por responsable, estimaci\u00f3n de tiempos, generaci\u00f3n de "
    "descripciones, exportaci\u00f3n.", body_style))
story.append(Paragraph("<b>Poblaci\u00f3n vinculada:</b> Responsables de los grupos de trabajo.", body_style))
story.append(PageBreak())

# ================= CAPÍTULO 3 =================
story.append(Paragraph("CAP\u00cdTULO 3. DISE\u00d1O METODOL\u00d3GICO", heading1))

story.append(Paragraph("3.1 Enfoque de investigaci\u00f3n", heading2))
story.append(Paragraph("Mixto (cuantitativo y cualitativo).", body_style))

story.append(Paragraph("3.2 Tipo o alcance del estudio", heading2))
story.append(Paragraph("Propositivo (dise\u00f1o de una soluci\u00f3n/software).", body_style))

story.append(Paragraph("3.3 Dise\u00f1o de investigaci\u00f3n", heading2))
story.append(Paragraph("Desarrollo de software iterativo e incremental, con arquitectura Clean Architecture y m\u00f3dulos funcionales definidos.", body_style))

story.append(Paragraph("3.4 Poblaci\u00f3n y muestra o participantes", heading2))
pop_items = [
    "<b>Unidad de an\u00e1lisis:</b> Casos del Maestro de Aranda procesados por responsable.",
    "<b>Poblaci\u00f3n:</b> Casos registrados en los archivos de prueba (Maestro de Casos).",
    "<b>Tama\u00f1o de la poblaci\u00f3n:</b> Variable seg\u00fan el archivo cargado (ej. 100+ casos en archivos de prueba).",
    "<b>Tipo de muestreo:</b> No probabil\u00edstico por conveniencia (archivos de prueba disponibles).",
    "<b>Criterios de inclusi\u00f3n:</b> Casos con estado Solucionado o Cerrado, categor\u00eda final configurada, responsable coincidente.",
    "<b>Criterios de exclusi\u00f3n:</b> Estados no procesables, categor\u00edas no configuradas, datos incompletos.",
]
story.append(ListFlowable(
    [ListItem(Paragraph(i, bullet_style), value='circle') for i in pop_items],
    bulletType='bullet', start='circle', leftIndent=0.5*inch))

story.append(Paragraph("3.5 Variables o categor\u00edas de an\u00e1lisis", heading2))
story.append(Paragraph("<b>Variables (cuantitativo):</b>", body_noindent))
vars_q = [
    "<b>Tiempo estimado (minutos):</b> escala de raz\u00f3n.",
    "<b>Estado del caso (procesable/no procesable):</b> escala nominal.",
    "<b>Categor\u00eda final:</b> escala nominal.",
    "<b>Cantidad de casos procesados vs rechazados:</b> escala de raz\u00f3n.",
]
story.append(ListFlowable(
    [ListItem(Paragraph(v, bullet_style), value='circle') for v in vars_q],
    bulletType='bullet', start='circle', leftIndent=0.75*inch))
story.append(Paragraph("<b>Categor\u00edas (cualitativo):</b>", body_noindent))
vars_ql = [
    "<b>Calidad de la descripci\u00f3n generada por IA.</b>",
    "<b>Usabilidad de la interfaz (Upload \u2192 Responsable \u2192 Resultados).</b>",
]
story.append(ListFlowable(
    [ListItem(Paragraph(v, bullet_style), value='circle') for v in vars_ql],
    bulletType='bullet', start='circle', leftIndent=0.75*inch))

story.append(Paragraph("3.6 T\u00e9cnicas e instrumentos", heading2))
tech = [
    "Revisi\u00f3n documental de requisitos y arquitectura.",
    "Pruebas unitarias (pytest) para validadores, filtros, normalizadores, Estimation Engine.",
    "Pruebas de integraci\u00f3n para PostgreSQL, repositories, Catalog Service, Excel Service, Ollama.",
    "Pruebas end-to-end para el flujo principal (Excel \u2192 Responsable \u2192 Casos \u2192 Filtrado \u2192 Estimaci\u00f3n \u2192 IA \u2192 Validaci\u00f3n \u2192 Resultado \u2192 Exportaci\u00f3n).",
    "Matriz de an\u00e1lisis de resultados.",
    "Gu\u00eda de evaluaci\u00f3n del producto.",
]
story.append(ListFlowable(
    [ListItem(Paragraph(t, bullet_style), value='circle') for t in tech],
    bulletType='bullet', start='circle', leftIndent=0.5*inch))

story.append(Paragraph("3.7 Validez, confiabilidad y rigor metodol\u00f3gico", heading2))
story.append(Paragraph("<b>Validez de contenido:</b> Revisi\u00f3n de documentos del proyecto (Project Charter, Arquitectura, M\u00f3dulos, Contratos).", body_style))
story.append(Paragraph("<b>Prueba piloto:</b> Ejecuci\u00f3n con archivos de prueba (test_data).", body_style))
story.append(Paragraph("<b>Consistencia interna:</b> Validaci\u00f3n de que los tiempos estimados est\u00e9n dentro del rango autorizado (m\u00ednimo \u2264 tiempo \u2264 m\u00e1ximo).", body_style))
story.append(Paragraph("<b>Triangulaci\u00f3n:</b> Comparaci\u00f3n entre reglas de negocio documentadas, implementaci\u00f3n en c\u00f3digo y resultados de pruebas.", body_style))

story.append(Paragraph("3.8 Procedimiento", heading2))
proc = [
    "Revisi\u00f3n documental del proyecto.",
    "Dise\u00f1o metodol\u00f3gico y arquitectura.",
    "Elaboraci\u00f3n y validaci\u00f3n de instrumentos (pruebas).",
    "Selecci\u00f3n de participantes/datos de prueba.",
    "Recolecci\u00f3n de informaci\u00f3n (ejecuci\u00f3n de casos de prueba).",
    "Organizaci\u00f3n y procesamiento (base de datos PostgreSQL).",
    "An\u00e1lisis e interpretaci\u00f3n de resultados.",
    "Elaboraci\u00f3n del informe.",
]
story.append(ListFlowable(
    [ListItem(Paragraph(p, bullet_style), value='circle') for p in proc],
    bulletType='bullet', start='circle', leftIndent=0.5*inch))

story.append(Paragraph("3.9 Plan de an\u00e1lisis", heading2))
story.append(Paragraph("<b>Cuantitativo:</b> Codificaci\u00f3n de resultados, base de datos en PostgreSQL, estad\u00edstica descriptiva (casos procesados, "
    "rechazados, tiempo promedio), tablas y gr\u00e1ficos.", body_style))
story.append(Paragraph("<b>Cualitativo:</b> Transcripci\u00f3n de evidencias, codificaci\u00f3n de calidad de descripciones, an\u00e1lisis tem\u00e1tico, "
    "interpretaci\u00f3n, triangulaci\u00f3n.", body_style))

story.append(Paragraph("3.10 Consideraciones \u00e9ticas", heading2))
ethics = [
    "Confidencialidad de los datos de los casos.",
    "Anonimizaci\u00f3n de informaci\u00f3n sensible.",
    "Derechos de autor y propiedad intelectual del software desarrollado.",
    "Tratamiento de datos personales conforme a normativa aplicable.",
    "Autorizaciones institucionales para el uso de datos de prueba.",
]
story.append(ListFlowable(
    [ListItem(Paragraph(e, bullet_style), value='circle') for e in ethics],
    bulletType='bullet', start='circle', leftIndent=0.5*inch))
story.append(PageBreak())

# ================= CAPÍTULO 4 =================
story.append(Paragraph("CAP\u00cdTULO 4. RESULTADOS", heading1))

story.append(Paragraph("4.1 Caracterizaci\u00f3n de los participantes o del contexto", heading2))
story.append(Paragraph("Descripci\u00f3n de los archivos de prueba utilizados, cantidad de casos, responsables, estados y categor\u00edas.", body_style))

story.append(Paragraph("4.2 Resultados del primer objetivo espec\u00edfico", heading2))
story.append(Paragraph("Procesamiento del maestro de casos y validaci\u00f3n de estructura. Tablas con casos le\u00eddos, errores de validaci\u00f3n, uploads registrados.", body_style))

story.append(Paragraph("4.3 Resultados del segundo objetivo espec\u00edfico", heading2))
story.append(Paragraph("Selecci\u00f3n de responsable y filtrado de casos. Tablas con casos por responsable, casos filtrados, casos excluidos.", body_style))

story.append(Paragraph("4.4 Resultados del tercer objetivo espec\u00edfico", heading2))
story.append(Paragraph("Identificaci\u00f3n de casos procesables seg\u00fan Cat\u00e1logo de Estados. Tablas con estados Solucionado/Cerrado vs no procesables.", body_style))

story.append(Paragraph("4.5 S\u00edntesis integrada de resultados", heading2))
story.append(Paragraph("Resumen de casos procesados, rechazados, tiempo estimado total, descripciones generadas, exportaciones realizadas. "
    "Cada resultado incluye: evidencia, tabla/figura, descripci\u00f3n objetiva, interpretaci\u00f3n inicial y relaci\u00f3n con el objetivo correspondiente.", body_style))
story.append(PageBreak())

# ================= CAPÍTULO 5 =================
story.append(Paragraph("CAP\u00cdTULO 5. DISCUSI\u00d3N", heading1))
story.append(Paragraph("Se comparan los resultados con los antecedentes, teor\u00edas y modelos del marco de referencia. Se responde: "
    "\u00bfQu\u00e9 significan los resultados? \u00bfCoinciden con estudios anteriores? \u00bfEn qu\u00e9 se diferencian? \u00bfQu\u00e9 explicaciones se formulan? "
    "\u00bfQu\u00e9 aportes realiza el estudio? \u00bfCu\u00e1les son sus implicaciones? Se discute la eficacia de la estimaci\u00f3n de tiempos dentro del rango autorizado, "
    "la calidad de las descripciones generadas por Ollama (qwen2.5-coder:3b) y la arquitectura Clean Architecture implementada.", body_style))
story.append(PageBreak())

# ================= CAPÍTULO 6 =================
story.append(Paragraph("CAP\u00cdTULO 6. PROPUESTA, INTERVENCI\u00d3N O PRODUCTO", heading1))
prop_items = [
    "<b>1. Nombre de la propuesta:</b> BOT-COMProject V1.",
    "<b>2. Fundamentaci\u00f3n:</b> Reducci\u00f3n del trabajo manual y estandarizaci\u00f3n de reportes de horas.",
    "<b>3. Problema que atiende:</b> Proceso manual, lento y no estandarizado de registro semanal de horas en COMProject.",
    "<b>4. Objetivo:</b> Automatizar el procesamiento de casos de Aranda para generar estimaciones de tiempo y descripciones profesionales.",
    "<b>5. Poblaci\u00f3n beneficiaria:</b> Responsables de los cuatro grupos de trabajo.",
    "<b>6. Componentes:</b> Gesti\u00f3n de Archivos, Excel Service, Gesti\u00f3n de Casos, Catalog Service, Case Repository, Estimation Engine, AI Service, Vista Previa, Exportaci\u00f3n, Frontend React.",
    "<b>7. Actividades:</b> Carga de Excel, selecci\u00f3n de responsable, procesamiento de casos, estimaci\u00f3n, generaci\u00f3n de descripciones, visualizaci\u00f3n, exportaci\u00f3n.",
    "<b>8. Responsables:</b> Equipo de desarrollo (Arquitecto, Backend & IA, Frontend).",
    "<b>9. Recursos:</b> Servidor PostgreSQL, Ollama local, frontend React, backend FastAPI.",
    "<b>10. Cronograma:</b> Incluir diagrama de Gantt.",
    "<b>11. Presupuesto:</b> Incluir desglose de costos si aplica.",
    "<b>12. Indicadores:</b> Casos procesados, casos rechazados, tiempo de procesamiento, descripciones generadas.",
    "<b>13. Mecanismo de seguimiento:</b> Pruebas unitarias, de integraci\u00f3n y end-to-end.",
    "<b>14. Evaluaci\u00f3n:</b> Validaci\u00f3n de que los tiempos est\u00e9n dentro del rango autorizado y que las descripciones cumplan el formato.",
    "<b>15. Condiciones de implementaci\u00f3n:</b> PostgreSQL, Ollama con qwen2.5-coder:3b, Python 3.11+, Node.js.",
]
story.append(ListFlowable(
    [ListItem(Paragraph(p, bullet_style), value='circle') for p in prop_items],
    bulletType='bullet', start='circle', leftIndent=0.5*inch))
story.append(PageBreak())

# ================= CAPÍTULO 7 =================
story.append(Paragraph("CAP\u00cdTULO 7. CONCLUSIONES Y RECOMENDACIONES", heading1))

story.append(Paragraph("7.1 Conclusiones", heading2))
story.append(Paragraph("Se respondi\u00f3 la pregunta de investigaci\u00f3n: la implementaci\u00f3n de BOT-COMProject incide positivamente en la "
    "eficiencia y estandarizaci\u00f3n del procesamiento de casos.", body_style))
story.append(Paragraph("Se retom\u00f3 el objetivo general: se desarroll\u00f3 el sistema capaz de procesar casos, filtrar por responsable, estimar "
    "tiempos y generar descripciones.", body_style))
story.append(Paragraph("Se respondi\u00f3 cada objetivo espec\u00edfico.", body_style))
story.append(Paragraph("Se derivaron directamente de los resultados del Cap\u00edtulo 4.", body_style))
story.append(Paragraph("Principales aportes: arquitectura desacoplada, Catalog Service centralizado, Estimation Engine con validaci\u00f3n de rango, IA local encapsulada.", body_style))

story.append(Paragraph("7.2 Recomendaciones", heading2))
recs = [
    "A la organizaci\u00f3n: adoptar el sistema para el registro semanal de horas.",
    "Al programa acad\u00e9mico: considerar la l\u00ednea de IA local en proyectos de software.",
    "Para futuras investigaciones: implementar integraci\u00f3n autom\u00e1tica con COMProject, autenticaci\u00f3n (JWT), roles y permisos, y ejecuci\u00f3n programada.",
]
story.append(ListFlowable(
    [ListItem(Paragraph(r, bullet_style), value='circle') for r in recs],
    bulletType='bullet', start='circle', leftIndent=0.5*inch))

story.append(Paragraph("7.3 Limitaciones", heading2))
lims = [
    "No hay integraci\u00f3n autom\u00e1tica con COMProject (qued\u00f3 para V2).",
    "No hay autenticaci\u00f3n ni gesti\u00f3n de usuarios en V1.",
    "Dependencia del modelo local Ollama y su disponibilidad.",
    "Alcance limitado a los archivos de prueba disponibles.",
]
story.append(ListFlowable(
    [ListItem(Paragraph(l, bullet_style), value='circle') for l in lims],
    bulletType='bullet', start='circle', leftIndent=0.5*inch))
story.append(PageBreak())

# ================= ELEMENTOS FINALES =================
story.append(Paragraph("ELEMENTOS FINALES", heading1))

story.append(Paragraph("1. Referencias", heading2))
story.append(Paragraph("Lista en formato APA 7, ordenada alfab\u00e9ticamente, con sangr\u00eda francesa y doble interlineado. Se incluyen referencias "
    "a Ollama, FastAPI, React, PostgreSQL, SQLAlchemy, Pydantic, Pandas y documentos del proyecto.", body_style))

story.append(Paragraph("2. Anexos", heading2))
story.append(Paragraph("3. Instrumentos", heading2))
story.append(Paragraph("Gu\u00edas de pruebas, matriz de an\u00e1lisis, instrumentos de evaluaci\u00f3n.", body_style))
story.append(Paragraph("4. Consentimientos informados", heading2))
story.append(Paragraph("Si aplica.", body_style))
story.append(Paragraph("5. Cartas de autorizaci\u00f3n", heading2))
story.append(Paragraph("Autorizaciones institucionales para uso de datos.", body_style))
story.append(Paragraph("6. Evidencias de validaci\u00f3n", heading2))
story.append(Paragraph("Reportes de pruebas unitarias, integraci\u00f3n, end-to-end.", body_style))
story.append(Paragraph("7. Matrices metodol\u00f3gicas", heading2))
story.append(Paragraph("Matriz de rastreo de objetivos, variables e instrumentos.", body_style))
story.append(Paragraph("8. Bases de datos", heading2))
story.append(Paragraph("Esquema de PostgreSQL, migraciones de Alembic, cat\u00e1logos de estados, tiempos y responsables.", body_style))
story.append(Paragraph("9. Evidencias del producto o intervenci\u00f3n", heading2))
story.append(Paragraph("Capturas de pantalla del frontend, Swagger del backend, archivos Excel exportados, logs de ejecuci\u00f3n.", body_style))

doc.build(story)
print("PDF generado: Informe_BOT_COMProject.pdf")