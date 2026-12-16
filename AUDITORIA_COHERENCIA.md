# Auditoría de coherencia para la nueva revisión

## Resultado de reconciliación

Las cifras de las tablas principales, el diagrama PRISMA, las tablas suplementarias S6–S7 y el registro fuente se contrastaron con una misma matriz de 125 publicaciones. Las 125 filas de S6–S7 y las puntuaciones de Appendix F coinciden con los registros fuente y con el archivo CSV. No se encontraron códigos ni puntuaciones con discrepancias entre esas salidas.

| Elemento | Recuento reconciliado |
|---|---:|
| Registros identificados | 697 |
| Duplicados retirados antes del cribado | 293 |
| Registros cribados | 404 |
| Exclusiones históricas de título/resumen | 254 (284 asignaciones E1–E7) |
| Copias duplicadas retiradas en cribado | 2 |
| Registros reabiertos durante la revisión | 26 |
| Exclusiones netas de cribado después de reabrir | 228 |
| Informes buscados / no recuperados | 174 / 13 |
| Textos completos evaluados | 161 |
| Exclusiones a texto completo | 33 (34 asignaciones) |
| Versiones duplicadas a texto completo | 3 |
| Publicaciones retenidas | **125 (64 fase inicial + 61 actualización)** |

Las identidades quedan verificadas por fase: 159 registros de la búsqueda inicial menos las exclusiones históricas (82), más 26 reabiertos, dejan 103 informes buscados; 93 textos completos disponibles, 29 exclusiones finales y 64 publicaciones retenidas. En la actualización: 245 cribados menos 172 exclusiones y dos copias duplicadas dejan 71 informes buscados; 68 se recuperaron, cuatro se excluyeron y tres versiones duplicadas dejan 61.

## Tablas y distribuciones contrastadas

- TA: T1=37, T2=12, T3=33, T4=23, T5=34, T6=41, T7=13.
- MD: M1=102, M2=14, M3=44, M4=20.
- AD: D1=125, D2=5, D3=23, D4=21, D5=2.
- VA: V1=43, V2=80, V3=11, V4=50.
- RC: C1=42, C2=99, C3=3, C4=13.
- Appraisal: Q1=2.00, Q2=1.91, Q3=1.72 entre 113 aplicables (12 NA), Q4=1.13, Q5=2.00. Categorías entre 113: 106 High, 7 Moderate y 0 Limited.
- Evaluación cuantitativa original: 80/125 (64.0%) y 80/114 (70.2%) al excluir las 11 síntesis secundarias puras.

Los tres cruces entre dimensiones se recalcularon con las mismas 125 filas que generan los marginales. Appendix B conserva el registro histórico de exclusiones E1–E7; Appendix E informa las 33 decisiones finales a texto completo. Los códigos de Appendix B no se presentan como motivos finales de las 228 exclusiones netas. Los números omitidos 24, 119 y 202 tienen nota explicativa. AutoGT y Beyond Authorial Burden aparecen dentro de las 33 exclusiones, no como dos exclusiones adicionales.

## Cribado humano, reevaluación y límites del registro

El manuscrito atribuye al equipo investigador de tres integrantes el cribado original de título/resumen y la primera codificación, y señala que el equipo discutió las diferencias. Los archivos conservados no contienen una decisión independiente previa a la discusión por cada registro. Por ello no es posible entregar un registro completo de votos humanos independientes, identificar reevaluaciones humanas artículo por artículo ni calcular acuerdo interevaluador. La tabla de disposición final para los 161 informes y la matriz codificada de 125 publicaciones son registros de decisiones finales, no valoraciones humanas duplicadas.

La reconstrucción fuente-a-fuente y la appraisal Q1–Q5 de la revisión se identifican como un único conjunto de evaluación documental asistida por ChatGPT. El registro de 21 verificaciones focalizadas conserva el resultado de las comprobaciones, pero no crea una reevaluación humana independiente. Los formularios A/B y de adjudicación siguen vacíos, porque completarlos retrospectivamente sin decisiones reales sería fabricar datos.

La respuesta a los revisores distingue los cambios implementados de esta limitación persistente. La preocupación sobre quién participó en una evaluación independiente queda transparentada, pero no queda satisfecha mediante una revisión humana duplicada que no está documentada. El equipo autor debe ratificar las decisiones científicas y, si se requiere evidencia de doble cribado/codificación, efectuarla ahora y conservar los juicios previos a discusión, reevaluaciones y resolución de discrepancias.

## Revisión de la carta

La carta contiene 23 respuestas con la preocupación resumida, la acción informada, la limitación que permanece cuando corresponde y ubicaciones por sección/apéndice. Las referencias a números de línea antiguos se retiraron. La respuesta confirma que AutoGT y Beyond Authorial Burden forman parte de las 33 exclusiones a texto completo.

## Verificación ejecutable

Desde esta carpeta, ejecutar:

```bash
python3 verificar_version.py
python3 auditoria_appraisal/verificar_auditoria.py
```

Ambos informes deben mostrar `PASS`. `verificar_version.py` recalcula los marginales, los cruces, los conteos PRISMA, los códigos y la correspondencia de las tablas. La segunda verificación revisa los 125 registros de appraisal, 21 fuentes inspeccionadas, que no se simularon votos humanos y las 23 respuestas con ubicación.


## Public source links

The 125 included records use 122 DOI links (including one arXiv preprint DOI) and three official CEUR source links. Local archive paths and hashes describe the assessed versions. Excluded or duplicate records without a verified bibliographic link have a blank source_url. See DOI_Y_ENLACES_125.csv.
