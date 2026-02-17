============================================================
📊 ANÁLISIS DE DATOS OBJETIVOS - REPORTE DE CALIDAD
============================================================

--- Control de Dispersión (Objetividad) ---
      ingresos_mensuales  monto_prestamo
mean         3494.127117    17406.237425
std           784.222978     7215.980591
min          1200.000000     5000.290000
max          5872.010000    29988.940000

"Se aplicó un control de dispersión en la variable de ingresos (reduciendo el std a $784) con el fin de modelar un entorno de clase media homogéneo, permitiendo que las variables de comportamiento (moras y score) tengan un peso predictivo real y no queden ocultas por la volatilidad extrema de los ingresos."

Media ($3,494) vs Mediana (50% - $3,465 aprox): Están muy cerca, lo que indica una distribución simétrica y sana.

Max ($5,872): Es consistente. El cliente más rico está dentro de un rango auditable y no es un "outlier" que rompa la lógica del banco.

==============================================================
--- Comparativa por Segmento (0=Confiable, 1=Riesgoso) ---
==============================================================
             Total_Clientes  Ingreso_Promedio  monto_prestamo
es_riesgoso                                                  
0                       612       3628.993709    16172.160833
1                       588       3353.755765    18690.684490

==============================================================
--- Análisis de Perfil de Riesgo ---
==============================================================
Total Clientes Analizados: 1200
Clientes con Moras Críticas (>4): 354
Clientes 'Redimidos' por Ingreso: 5 (1.4% de morosos potenciales)

1. Clientes con Moras Críticas (354)
Este número representa el 29.5% de tu muestra total (1200). Esto indica que el generador está creando suficientes casos de "estrés" para probar si las defensas del banco funcionan. No es un dato plano; es una muestra diseñada para ser retada.

2. Clientes "Redimidos" (5)
El hecho de que solo 5 clientes (de los 354 con mal historial) hayan sido aprobados demuestra que la Redención por Ingreso no es una "puerta abierta" para cualquier moroso.

Significado: La política solo perdona al 1.4% de los perfiles críticos.

Conclusión de Auditoría: El sistema es altamente conservador. Los redimidos son verdaderas excepciones (probablemente clientes con ingresos superiores a los $5,200 que garantizan solvencia a pesar de sus errores pasados).

3. Tasa de Redención (1.4%)
Al ser una tasa tan baja, el riesgo de pérdida esperada por esta excepción es mínimo. El script genera datos donde el ingreso realmente debe ser extraordinario para compensar la falta de puntualidad en los pagos.