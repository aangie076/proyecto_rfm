# Motor de Segmentación de Clientes (RFM Simplificado)

## Problema de Negocio
El equipo de marketing necesita clasificar automáticamente la cartera de clientes según su comportamiento de compra (Recencia, Frecuencia y Valor Monetario) para diseñar campañas personalizadas y optimizar el presupuesto comercial.

## Reglas de Negocio Aplicadas
* **Inactivo:** Más de 180 días sin comprar (`dias_ultima_compra > 180`).
* **En riesgo:** Clientes recurrentes (`frecuencia_compras >= 5`) que llevan más de 60 días sin comprar.
* **VIP:** Compra reciente (`<= 30 días`), alta frecuencia (`>= 10 compras`) y gasto elevado (`>= $1,500`).
* **Leal:** Compra reciente (`<= 60 días`) y frecuencia media-alta (`>= 5 compras`).
* **Nuevo:** Clientes recientes con menos de 5 compras.

## Métricas Calculadas y Hallazgos Principales
Sobre una cartera total de **8 clientes** y **$9,785.00** en ingresos históricos:

| Segmento | Clientes | Ingreso Total | % del Ingreso | Acción Recomendada |
| :--- | :---: | :---: | :---: | :--- |
| **VIP** | 2 | $5,600.00 | 57.2% | Fidelización exclusiva; representan más de la mitad de los ingresos. |
| **En riesgo** | 2 | $2,950.00 | 30.1% | Campaña urgente de reactivación con descuentos personalizados. |
| **Leal** | 1 | $950.00 | 9.7% | Estrategias de *cross-selling* para convertirlo en VIP. |
| **Nuevo** | 1 | $180.00 | 1.8% | Secuencia de bienvenida para incentivar la segunda compra. |
| **Inactivo** | 2 | $105.00 | 1.1% | Automatización de bajo costo; bajo retorno esperado. |

## Estructura del Código
El proyecto está desarrollado exclusivamente en Python estándar sin librerías externas, dividido en 4 funciones modulares:
1. `clasificar_cliente()`: Evalúa las métricas RFM individuales y devuelve la etiqueta.
2. `segmentar_cartera()`: Procesa la lista completa de clientes.
3. `resumir_cartera()`: Agrupa el conteo de clientes e ingresos por segmento.
4. `mostrar_reporte()`: Imprime los resultados formateados en consola.