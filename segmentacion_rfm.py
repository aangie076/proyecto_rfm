clientes_rfm = [
    {"cliente_id": "CL01", "nombre": "Ana Silva", "frecuencia_compras": 15, "gasto_total": 2400.0, "dias_ultima_compra": 5},
    {"cliente_id": "CL02", "nombre": "Luis Gomez", "frecuencia_compras": 8, "gasto_total": 950.0, "dias_ultima_compra": 20},
    {"cliente_id": "CL03", "nombre": "Carla Ruiz", "frecuencia_compras": 12, "gasto_total": 1850.0, "dias_ultima_compra": 110},
    {"cliente_id": "CL04", "nombre": "Pedro Diaz", "frecuencia_compras": 1, "gasto_total": 45.0, "dias_ultima_compra": 240},
    {"cliente_id": "CL05", "nombre": "Elena Mora", "frecuencia_compras": 2, "gasto_total": 180.0, "dias_ultima_compra": 12},
    {"cliente_id": "CL06", "nombre": "Jorge Pino", "frecuencia_compras": 9, "gasto_total": 1100.0, "dias_ultima_compra": 95},
    {"cliente_id": "CL07", "nombre": "Sofia Lara", "frecuencia_compras": 20, "gasto_total": 3200.0, "dias_ultima_compra": 3},
    {"cliente_id": "CL08", "nombre": "Mario Soto", "frecuencia_compras": 1, "gasto_total": 60.0, "dias_ultima_compra": 300}
]


def clasificar_cliente(cliente):
    """Evalúa las métricas RFM de un cliente y devuelve su segmento."""
    recencia = cliente["dias_ultima_compra"]
    frecuencia = cliente["frecuencia_compras"]
    gasto = cliente["gasto_total"]

    if recencia > 180:
        return "Inactivo"
    elif recencia > 60 and frecuencia >= 5:
        return "En riesgo"
    elif recencia <= 30 and frecuencia >= 10 and gasto >= 1500:
        return "VIP"
    elif recencia <= 60 and frecuencia >= 5:
        return "Leal"
    else:
        return "Nuevo"


def segmentar_cartera(lista_clientes):
    """Asigna la etiqueta de segmento a cada cliente de la cartera."""
    clientes_segmentados = []
    for cliente in lista_clientes:
        registro = cliente.copy()
        registro["segmento"] = clasificar_cliente(cliente)
        clientes_segmentados.append(registro)
    return clientes_segmentados


def resumir_cartera(clientes_segmentados):
    """Agrupa cantidad de clientes e ingresos totales por segmento."""
    resumen = {
        "VIP": {"cantidad": 0, "ingresos": 0.0},
        "Leal": {"cantidad": 0, "ingresos": 0.0},
        "En riesgo": {"cantidad": 0, "ingresos": 0.0},
        "Nuevo": {"cantidad": 0, "ingresos": 0.0},
        "Inactivo": {"cantidad": 0, "ingresos": 0.0}
    }

    for cliente in clientes_segmentados:
        seg = cliente["segmento"]
        resumen[seg]["cantidad"] += 1
        resumen[seg]["ingresos"] += cliente["gasto_total"]

    return resumen


def mostrar_reporte(clientes_segmentados, resumen):
    """Imprime en consola el detalle por cliente y el resumen de negocio."""
    print("=== DETALLE DE SEGMENTACIÓN POR CLIENTE ===")
    for c in clientes_segmentados:
        print(f"{c['cliente_id']} - {c['nombre']:<12} | Segmento: {c['segmento']:<10} | Gasto: ${c['gasto_total']:.2f}")

    print("\n=== RESUMEN DE CARTERA RFM ===")
    ingreso_total_cartera = sum(datos["ingresos"] for datos in resumen.values())
    
    for segmento, datos in resumen.items():
        porcentaje = (datos["ingresos"] / ingreso_total_cartera * 100) if ingreso_total_cartera > 0 else 0
        print(f"{segmento:<10} -> Clientes: {datos['cantidad']} | Aporte: ${datos['ingresos']:>8.2f} ({porcentaje:.1f}%)")


if __name__ == "__main__":
    cartera_etiquetada = segmentar_cartera(clientes_rfm)
    resumen_rfm = resumir_cartera(cartera_etiquetada)
    mostrar_reporte(cartera_etiquetada, resumen_rfm)