# ACTA DE CIERRE TÉCNICO — RT07.4

## TRCG — CÓDIGO VIAJER

### Auditoría final del programa de restauración científica y técnica

## 1. Identificación

| Campo | Valor |
|---|---|
| Proyecto | TRCG — Código Viajer |
| Repositorio | trgc-codigo-viajer-spec |
| Síntesis científica | Fase IX |
| Fecha de cierre | 2026-12-01 |
| Programa | RT03–RT07.4 |
| Estado técnico | PASS |
| Estado científico | Investigación abierta |
| Evaluación técnica interna | 9.19/10 |
| Licencia conjunta | Formalización pendiente |

Repositorio oficial:

https://github.com/javier-viajer/trgc-codigo-viajer-spec

Commit de referencia auditado:

a335e632233a84465014320035f9779fc3139816

## 2. Objeto del acta

El presente documento registra la finalización del programa de restauración técnica y consolidación documental del repositorio conjunto TRCG–Código Viajer.

Su finalidad es establecer una referencia verificable del estado alcanzado, preservar los resultados matemáticos históricos y delimitar los problemas científicos pendientes.

El cierre técnico no implica clausura matemática absoluta ni validación física.

## 3. Alcance del programa

| Etapa | Intervención | Resultado |
|---|---|---|
| RT03 | Normalización de entornos | PASS |
| RT04-A | Recuperación de archivos científicos | PASS |
| RT04-B | Corrección del jacobiano angular | PASS |
| RT04-C | Verificación dinámica | PASS |
| RT05-A | Operadores e invariantes | PASS |
| RT05-B | Simetrías y espacios cociente | PASS |
| RT05-C | Lyapunov y estabilidad | PASS |
| RT05-D | Inyectividad y recuperabilidad | PASS |
| RT06 | Integración continua científica | PASS |
| RT07.3 | Consolidación documental | PASS |
| RT07.4 | Auditoría técnica final | PASS |

RT01, RT02, RT07.1 y RT07.2 corresponden al repositorio independiente del Código Viajer.

## 4. Normalización del entorno científico

RT03 estableció un entorno de referencia documentado.

| Dependencia | Versión |
|---|---|
| Python | 3.13.5 |
| NumPy | 2.3.5 |
| SciPy | 1.17.0 |
| mpmath | 1.3.0 |
| NetworkX | 3.6.1 |
| Numba | 0.65.1 |
| pytest | 8.3.5 |

Se incorporaron:

- requirements.txt.
- requirements-dev.txt.
- ENVIRONMENTS.md.
- Workflow de verificación del entorno.

Resultado: 7 pruebas superadas.

Los entornos históricos conservan sus propias dependencias.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46521430573

## 5. Restauración de motores y fuentes

### 5.1. RT04-A

Se recuperaron cuatro archivos científicos:

- convergence/injectivity_closure_audit.py
- convergence/injectivity_closure_results.json
- convergence/kkt_injectivity_audit.py
- convergence/kkt_injectivity_results.json

La recuperación incorporó comprobaciones de integridad.

Los resultados originales recuperados no fueron recalibrados.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46523843885

### 5.2. RT04-B

Se corrigió el tratamiento de diferencias angulares en el jacobiano numérico de 47 dimensiones.

La corrección evita errores artificiales asociados a saltos de representación modular.

Resultado: 35 pruebas específicas.

La validez de la diferencia angular principal requiere perturbaciones compatibles con la identificación angular local.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46609172954

### 5.3. RT04-C

Se verificaron:

- Geometría nodal.
- Topología relacional.
- Acoplamiento.
- Simetrías.
- Evolución dinámica.
- Neutralidad angular.
- Estabilidad espectral.
- Umbrales de estabilidad.

Resultado acumulado RT04-B y RT04-C:

87 pruebas superadas.

Primer umbral de estabilidad localizado:

c ≈ 0.029402413.

El valor corresponde al modelo estudiado y no constituye una constante física universal.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46610667557

## 6. Consolidación matemática

### 6.1. RT05-A

Operadores e invariantes.

Resultado: 127 pruebas superadas.

Áreas verificadas:

- Correspondencia entre operadores.
- Conservación de masa relacional.
- Normalización.
- Escalado.
- Equilibrios homogéneos.
- Equivarianza.
- Controles negativos.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46612168079

### 6.2. RT05-B

Simetrías y espacios cociente.

Resultado: 163 pruebas superadas.

Áreas verificadas:

- Grupos de simetría.
- Rotaciones.
- Permutaciones estratificadas.
- Órbitas.
- Equivariancia.
- Proyecciones invariantes.
- Reconstrucción.
- Colisiones y pérdida de información.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46613836787

### 6.3. RT05-C

Lyapunov, equilibrios y estabilidad.

Resultado: 184 pruebas superadas.

Áreas verificadas:

- Monotonía.
- Equilibrios de soporte reducido.
- Equilibrios de soporte superior.
- Espectros tangentes.
- Umbrales de estabilidad.
- Selecciones de Perron.
- Coexistencia de atractores.
- Controles negativos.

Los resultados se restringen a sus hipótesis matemáticas.

No se establece unicidad universal de los equilibrios.

### 6.4. RT05-D

Inyectividad y recuperabilidad.

Resultado: 126 pruebas superadas.

Se verificaron controles relativos a inyectividad, no inyectividad y recuperación de información.

Los resultados permanecen restringidos a los dominios y regímenes estudiados.

No se establece recuperabilidad universal.

## 7. Integración continua RT06

| Bloque | Pruebas superadas |
|---|---:|
| Entorno científico | 7 |
| Dinámica y jacobiano | 87 |
| Operadores | 127 |
| Simetrías y espacios cociente | 163 |
| Lyapunov y estabilidad | 184 |
| Inyectividad y recuperabilidad | 126 |
| Total | 694 |

Fallos: 0.

Omisiones: 0.

Resultado integrado: PASS.

Ejecución original:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46621367290

Última ejecución auditada:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46643149237

Resultado: SUCCESS.

Las 694 pruebas constituyen una batería técnica y científica de regresión.

No representan 694 teoremas independientes.

## 8. Integridad de evidencias

La auditoría del paquete original RT06 confirmó:

- 46 archivos registrados en el manifiesto de fuentes.
- 17 archivos contenidos en el paquete de evidencias.
- 16 huellas SHA-256 de evidencias verificadas.
- Seis informes de pruebas.
- Resultado integrado satisfactorio.

Identificador del artefacto original:

15472618165

La integración continua incorpora controles de consistencia del entorno, integridad histórica y resultados estructurados.

La disponibilidad temporal de los artefactos no equivale a conservación permanente.

## 9. Reproducciones históricas

| Campaña | Ejecución registrada |
|---|---|
| Fase V | SUCCESS |
| Fase VI | SUCCESS |
| CERT10B30 | SUCCESS |
| CERT10C08 | SUCCESS |
| Fase VIII | SUCCESS |
| Fase IX documental | SUCCESS |

Referencias:

- [Fase V](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46482814623).
- [Fase VI](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46257317457).
- [CERT10B30](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46366333220).
- [CERT10C08](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46405216764).
- [Fase VIII](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46464568824).
- [Fase IX](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46510175907).

Estas ejecuciones acreditan el alcance de sus procedimientos específicos.

Debe distinguirse entre:

- Verificación de certificados.
- Reproducción de auditorías.
- Regeneración de resultados.
- Repetición integral de campañas originales.

No se afirma que todas las campañas históricas hayan sido repetidas íntegramente.

## 10. Preservación científica

Se mantienen los resultados documentados relativos a:

- Operadores relacionales.
- Invariantes.
- Simetrías.
- Equivariancia.
- Espacios cociente.
- Equilibrios.
- Funciones de Lyapunov.
- Estabilidad.
- Bifurcaciones.
- Convergencia.
- Inyectividad y no inyectividad.
- Recuperabilidad.
- Dominancia apical.
- Correspondencias dinámicas parciales.
- Recurrencia discreta.
- Certificación espectral.

Cada resultado conserva sus hipótesis, dominios y limitaciones.

La auditoría técnica no modifica su clasificación epistemológica.

Los resultados negativos y contraejemplos permanecen como parte esencial del programa científico.

## 11. Consolidación documental RT07.3

Se actualizaron:

- README.md.
- STATUS.md.
- CHANGELOG.md.

Durante la auditoría se detectó una incorporación incorrecta del STATUS del repositorio independiente.

El error fue corregido.

La última inspección confirmó la presencia del documento correspondiente al repositorio conjunto.

La comparación de commits confirmó que las intervenciones documentales afectaron exclusivamente a los tres archivos previstos.

Los operadores, certificados y documentos internos de la Fase IX permanecieron intactos durante esta consolidación.

Resultado: PASS.

## 12. Evaluación técnica final

La evaluación utiliza diez criterios con idéntica ponderación.

| Criterio | Puntuación |
|---|---:|
| Arquitectura | 9.4 |
| Implementación | 9.3 |
| Pruebas | 9.6 |
| Reproducibilidad | 9.5 |
| Fundamentación matemática | 9.2 |
| Documentación | 9.4 |
| Trazabilidad | 9.5 |
| Gobernanza científica | 9.7 |
| Licencia | 7.0 |
| Mantenibilidad | 9.3 |
| Media final | 9.19 |

Evaluación anterior: 8.87/10.

Evaluación final: 9.19/10.

Mejora: 0.32 puntos.

La evaluación constituye una valoración técnica interna y cualitativa.

No es una certificación emitida por una entidad externa.

## 13. Criterios de cierre

| Criterio | Estado |
|---|---|
| Entorno científico documentado | Cumplido |
| Recuperación de archivos identificados en RT04-A | Cumplido |
| Corrección del jacobiano angular | Cumplido |
| Verificación dinámica | Cumplido |
| Consolidación de pruebas matemáticas | Cumplido |
| Integración continua | Cumplido |
| Consolidación documental | Cumplido |
| Preservación histórica | Cumplido dentro del alcance auditado |
| Delimitación científica | Cumplido |

El programa de restauración técnica queda cerrado dentro de los criterios establecidos.

## 14. Problemas científicos abiertos

Permanecen abiertos:

1. Recuperación de la fuente auténtica de los 264 triples.
2. Formalización relacional completa de R.
3. Caracterización exhaustiva de regímenes dinámicos.
4. Extensión de los resultados de recuperabilidad.
5. Alcance de las correspondencias entre modelos.
6. Necesidad del cuarto factor.
7. Independencia e irreducibilidad del cuarto factor.
8. Universalidad e identificabilidad.
9. Capacidad predictiva.
10. Evaluación científica externa.
11. Validación física y experimental.

La ausencia de una fuente auténtica no autoriza su reconstrucción arbitraria.

La investigación del cuarto factor permanece abierta mediante el programa CERT-λ.

## 15. Limitaciones técnicas pendientes

- Cobertura porcentual global del código no medida.
- Reproducción integral de todas las campañas no establecida.
- Conservación permanente de evidencias pendiente.
- Auditoría externa pendiente.
- Formalización de la licencia conjunta pendiente.

Estas limitaciones se registran expresamente.

No se consideran resueltas mediante el presente cierre técnico.

## 16. Situación de licencia

La licencia MIT se encuentra declarada históricamente.

La formalización de un archivo LICENSE en la raíz del repositorio conjunto requiere confirmar la titularidad y las autorizaciones correspondientes.

El presente documento no introduce una nueva concesión de licencia ni modifica los derechos existentes.

## 17. Política de preservación

Se establecen como referencias:

- Síntesis científica de la Fase IX.
- Commit final auditado.
- Ejecuciones verificadas.
- Certificados históricos.
- Manifiestos de integridad.
- Resultados originales.
- Registro de problemas abiertos.

Toda futura modificación deberá justificar su alcance y preservar la trazabilidad.

Los artefactos de GitHub Actions deberán archivarse permanentemente.

No se afirma que dicho archivo permanente haya sido completado.

Las campañas congeladas no deberán modificarse.

## 18. Independencia de las investigaciones

El Código Viajer independiente mantiene su propio repositorio:

https://github.com/javier-viajer/codigo-viajer-spec

Su versión de referencia es v1.2.1.

El cierre técnico del validador independiente no demuestra equivalencia global con la TRCG.

Las correspondencias matemáticas parciales conservan sus hipótesis específicas.

La autonomía de las investigaciones queda preservada.

## 19. Gobernanza científica

Nivel II retenido.

Nivel III abierto.

λ reservado al cuarto factor.

Episodio 44 congelado.

Versiones experimentales v1.6 y v1.7 aisladas.

Sin reescalados post hoc.

Sin ascenso automático.

Sin equivalencias impuestas.

Preservación de resultados negativos.

Autonomía de las investigaciones.

La convergencia debe constituir una conclusión y nunca una condición impuesta de partida.

## 20. Declaración final

Se declara finalizado el programa de restauración técnica del repositorio conjunto TRCG–Código Viajer dentro del alcance documentado.

La Fase IX permanece como síntesis científica de referencia.

La integración continua RT06 permanece como mecanismo de verificación técnica.

La auditoría RT07.4 registra la consolidación alcanzada sin alterar las conclusiones matemáticas históricas.

No se declara clausura científica absoluta, equivalencia universal entre modelos ni validación física.

La investigación permanece abierta.

## 21. Documentación relacionada

- [README](README.md)
- [STATUS](STATUS.md)
- [CHANGELOG](CHANGELOG.md)
- [Entornos científicos](ENVIRONMENTS.md)
- [Documento maestro IX](convergence/phase_ix/PHASE_IX_MASTER_DOCUMENT.md)
- [Registro de teoremas](convergence/phase_ix/THEOREM_REGISTRY.md)
- [Clausura científica](convergence/phase_ix/SCIENTIFIC_CLOSURE.md)
- [Problemas abiertos](convergence/phase_ix/OPEN_PROBLEMS.md)
- [Reproducibilidad](convergence/phase_ix/REPRODUCIBILITY_INDEX.md)
- [Investigación del cuarto factor](convergence/phase_ix/FOURTH_FACTOR_RESEARCH.md)

---

ACTA RT07.4

Resultado técnico: PASS.

Evaluación interna: 9.19/10.

Restauración técnica: CERRADA.

Investigación científica: ABIERTA.

Fecha: 2026-12-01.
