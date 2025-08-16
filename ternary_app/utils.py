import matplotlib.pyplot as plt
import ternary
import os
import io
import matplotlib.pyplot as plt
import ternary
import os
from django.conf import settings
from django.core.files.base import ContentFile
import io
from collections import defaultdict
def generar_diagrama_ternario(diagram_instance):
    from collections import defaultdict

    # Ya no uses points aquí, pasamos directamente al parseo estructurado
    labels = [diagram_instance.label_a, diagram_instance.label_b, diagram_instance.label_c]
    title = diagram_instance.title
    show_grid = diagram_instance.show_grid

    parsed_points = diagram_instance.get_points_list()
    if not parsed_points:
        return None

    fig, ax = plt.subplots(figsize=(7, 6))
    scale = 1
    tax = ternary.TernaryAxesSubplot(ax=ax, scale=scale)
    tax.boundary(linewidth=2.0)

    if show_grid:
        tax.gridlines(multiple=0.1, color="gray", linestyle="dotted")
    tax.clear_matplotlib_ticks()

    # Etiquetas de vértices
    fontsize = 14
    tax.right_corner_label(labels[0], fontsize=fontsize, offset=0.03)
    tax.top_corner_label(labels[1], fontsize=fontsize, offset=0.15)
    tax.left_corner_label(labels[2], fontsize=fontsize, offset=0.03)

    # Agrupar por serie
    series = defaultdict(list)
    colors = {}

    for serie, color, punto in parsed_points:
        series[serie].append(punto)
        colors[serie] = color

    for serie, puntos in series.items():
        tax.scatter(puntos, marker='o', label=serie, color=colors.get(serie, 'black'), s=50)

    tax.legend()
    tax.set_title(title, fontsize=16, pad=20)
    tax.get_axes().axis('off')
    tax._redraw_labels()
    plt.tight_layout()

    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=300, bbox_inches='tight', transparent=True)
    buffer.seek(0)

    filename = f"ternary_{diagram_instance.id}_{diagram_instance.created_at.strftime('%Y%m%d_%H%M%S')}.png"
    diagram_instance.image.save(filename, ContentFile(buffer.getvalue()), save=False)

    plt.close()
    buffer.close()

    return diagram_instance.image.url
def procesar_csv_a_texto(csv_file):
    """
    Lee un archivo CSV y lo convierte en texto para almacenar en `points_data`.
    Formato de salida: 'Serie,Color,A,B,C|Serie,Color,A,B,C|...'
    """
    decoded_file = csv_file.read().decode('utf-8')
    io_string = io.StringIO(decoded_file)
    reader = csv.DictReader(io_string)

    lines = []
    for row in reader:
        try:
            serie = row['serie']
            color = row['color']
            a = float(row['A'])
            b = float(row['B'])
            c = float(row['C'])
            if abs(a + b + c - 1.0) > 0.01:
                continue
            lines.append(f"{serie},{color},{a},{b},{c}")
        except:
            continue

    return '|'.join(lines)