# ESTADO CIENTÍFICO Y TÉCNICO

## TRCG — Código Viajer

Fecha: 2026-12-01.

## 1. Estado general

| Área | Estado |
|---|---|
| Investigación matemática | Activa |
| Fases I–IX | Síntesis interna incorporada |
| Restauración RT03–RT06 | Verificada |
| Integración continua | Operativa |
| Pruebas integradas | 694/694 |
| RT07.3 | Consolidación documental |
| RT07.4 | Auditoría final en verificación |
| Certificación científica integral | Pendiente |
| Equivalencia topológica global | Excluida para los espacios completos considerados |
| Fuente auténtica de los 264 triples | Pendiente |
| Cuarto factor | Abierto |
| Auditoría externa | Pendiente |
| Validación física | Pendiente |
| Formalización de licencia conjunta | Pendiente |

La restauración técnica no implica clausura científica absoluta.

## 2. Clasificación epistemológica

Los resultados deben distinguirse entre:

- Demostraciones matemáticas bajo hipótesis explícitas.
- Certificaciones específicas.
- Verificaciones numéricas.
- Hipótesis pendientes de contraste.
- Problemas abiertos.

Una verificación numérica no constituye automáticamente una demostración general.

## 3. Estado matemático

| Área | Situación |
|---|---|
| Operadores relacionales | Resultados establecidos en dominios específicos |
| Invariantes | Resultados condicionados |
| Simetrías | Clasificación y verificaciones disponibles |
| Equivariancia | Correspondencias parciales |
| Espacios cociente | Resultados y limitaciones documentados |
| Funciones de Lyapunov | Resultados bajo hipótesis |
| Equilibrios | Clasificaciones específicas |
| Estabilidad | Resultados locales |
| Bifurcaciones | Resultados analíticos y numéricos delimitados |
| Convergencia | Resultados condicionados |
| Inyectividad | Regímenes específicos |
| No inyectividad | Contraejemplos y certificados disponibles |
| Recuperabilidad | Resultados parciales |
| Dominancia apical | Resultados analíticos y estadísticos delimitados |
| Correspondencias PP–CV–TRCG | Parciales |
| Equivalencia global | Excluida topológicamente |
| Necesidad del cuarto factor | Abierta |
| Irreducibilidad del cuarto factor | Abierta |
| Universalidad del cuarto factor | Abierta |

Consultar el registro de teoremas de la Fase IX para las hipótesis, demostraciones y limitaciones correspondientes.

## 4. Restauración técnica

### RT03 — Entorno científico

Estado: VERIFICADO.

- Dependencias identificadas.
- Entorno general documentado.
- Entornos históricos diferenciados.
- Comprobaciones automatizadas.

Resultado: 7 pruebas superadas.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46521430573

### RT04-A — Recuperación histórica

Estado: VERIFICADO.

Archivos recuperados:

- convergence/injectivity_closure_audit.py
- convergence/injectivity_closure_results.json
- convergence/kkt_injectivity_audit.py
- convergence/kkt_injectivity_results.json

La recuperación mantiene la integridad de las fuentes históricas.

No equivale a repetir las campañas completas.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46523843885

### RT04-B — Jacobiano angular

Estado: VERIFICADO.

Se corrigió el tratamiento de diferencias angulares en el jacobiano numérico.

Resultado: 35 pruebas específicas.

La corrección requiere perturbaciones compatibles con la identificación angular local.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46609172954

### RT04-C — Dinámica

Estado: VERIFICADO.

- Geometría nodal.
- Topología relacional.
- Acoplamiento.
- Simetrías.
- Estabilidad espectral.
- Neutralidad angular.
- Evolución dinámica.

Resultado acumulado RT04-B y RT04-C:

87 pruebas superadas.

Primer umbral de estabilidad localizado:

c ≈ 0.029402413.

Este resultado corresponde al modelo estudiado y no constituye una constante física universal.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46610667557

### RT05-A — Operadores e invariantes

Estado: VERIFICADO.

Resultado: 127 pruebas superadas.

Se verificaron correspondencias entre operadores, conservación de masa relacional, normalización, escalado y controles negativos.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46612168079

### RT05-B — Simetrías y espacios cociente

Estado: VERIFICADO.

Resultado: 163 pruebas superadas.

Se verificaron grupos, rotaciones, permutaciones estratificadas, órbitas, equivariancia, proyecciones y colisiones.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46613836787

### RT05-C — Lyapunov y estabilidad

Estado: VERIFICADO.

Resultado: 184 pruebas superadas.

Se verificaron monotonía, equilibrios, espectros tangentes, soportes reducidos y superiores, estabilidad y coexistencia de atractores.

No se establece unicidad universal de los equilibrios.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46615631227

### RT05-D — Inyectividad y recuperabilidad

Estado: VERIFICADO.

Resultado: 126 pruebas superadas.

Los resultados se restringen a los dominios y regímenes estudiados.

No se afirma recuperabilidad universal.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46617661065

### RT06 — Integración continua científica

Estado: VERIFICADO.

| Bloque | Pruebas superadas |
|---|---:|
| Entorno científico | 7 |
| Dinámica | 87 |
| Operadores | 127 |
| Simetrías | 163 |
| Estabilidad | 184 |
| Inyectividad | 126 |
| Total | 694 |

Fallos: 0.

Omisiones: 0.

Ejecución original:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46621367290

Revalidación posterior a la actualización documental:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46641122693

Controles adicionales:

- Consistencia de dependencias.
- Integridad de fuentes.
- Comparación con referencias históricas.
- Informes estructurados.
- Manifiestos SHA-256.

La verificación del paquete original confirmó 17 archivos contenidos y 16 huellas SHA-256 de evidencias correctas.

El manifiesto de fuentes contiene 46 archivos.

Las 694 pruebas no representan 694 teoremas independientes.

### RT07.3 — Consolidación documental

Alcance:

- README.md.
- STATUS.md.
- CHANGELOG.md.
- Actualización de evidencias.
- Clarificación de limitaciones.
- Identificación de la situación de licencia.

La consolidación conserva los operadores, certificados, campañas históricas y documentación interna de la Fase IX.

### RT07.4 — Auditoría técnica final

La auditoría compara las fuentes y documentos de ambos repositorios con sus referencias previamente verificadas.

La comparación del repositorio conjunto confirmó que los primeros tres commits de RT07.3 modificaron exclusivamente README.md, STATUS.md y CHANGELOG.md.

Se identificó una incorporación incorrecta del STATUS del repositorio independiente en el repositorio conjunto.

La presente sustitución corrige ese error documental.

La clausura definitiva queda condicionada a la comprobación de esta corrección en GitHub.

## 5. Reproducibilidad histórica

| Campaña | Estado |
|---|---|
| Fase V | Ejecución satisfactoria registrada |
| Fase VI | Ejecución satisfactoria registrada |
| CERT10B30 | Ejecución satisfactoria registrada |
| CERT10C08 | Ejecución satisfactoria registrada |
| Fase VIII | Ejecución satisfactoria registrada |
| Fase IX | Instalación documental satisfactoria |

Referencias:

- [Fase V](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46482814623).
- [Fase VI](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46257317457).
- [CERT10B30](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46366333220).
- [CERT10C08](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46405216764).
- [Fase VIII](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46464568824).
- [Fase IX](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46510175907).

Debe distinguirse la reproducción de auditorías y certificados de la repetición integral de las campañas originales.

## 6. Investigación del cuarto factor

Permanecen abiertas las cuestiones de:

- Influencia estructural.
- Necesidad.
- Independencia.
- Irreducibilidad.
- Universalidad.
- Identificabilidad.
- Capacidad predictiva.

La existencia de un parámetro experimental no demuestra la existencia de una nueva entidad física.

La identificación entre dicho parámetro y λ exige justificación independiente.

El programa CERT-λ permanece abierto.

## 7. Independencia del Código Viajer

Repositorio independiente:

https://github.com/javier-viajer/codigo-viajer-spec

Estado:

- Validador v1.2.1.
- 225 casos de prueba.
- Cuatro versiones de Python verificadas.
- 900 ejecuciones de pruebas satisfactorias.
- RT07.1 experimental verificada.
- RT07.2 documental incorporada.

La validación del software independiente no establece equivalencia matemática global con la TRCG.

## 8. Problemas pendientes

- Fuente auténtica de los 264 triples.
- Caracterización exhaustiva de regímenes dinámicos.
- Formalización relacional completa.
- Cuarto factor.
- Cobertura porcentual global del código.
- Reproducción integral de todas las campañas.
- Conservación permanente de evidencias.
- Formalización de licencia conjunta.
- Auditoría científica externa.
- Validación física.

No se reconstruirán fuentes o valores históricos sin evidencia suficiente.

## 9. Política de reproducibilidad

Toda verificación debe identificar:

- Fuente.
- Commit.
- Entorno.
- Parámetros.
- Semillas.
- Tolerancias.
- Método de cálculo.
- Resultados.
- Evidencias.
- Limitaciones.

Los artefactos temporales de GitHub Actions no sustituyen un archivo científico permanente.

Los resultados históricos no deben sobrescribirse sin autorización y trazabilidad.

## 10. Gobernanza científica

Nivel II retenido.

Nivel III abierto.

λ reservado al cuarto factor.

Episodio 44 congelado.

Versiones experimentales v1.6 y v1.7 aisladas.

Sin reescalados post hoc.

Sin ascenso automático.

Sin equivalencias impuestas.

La convergencia debe constituir una conclusión demostrada.

## 11. Autoría y licencia

Se mantiene la atribución histórica al ecosistema de Javier Viajer.

La licencia MIT se encuentra declarada históricamente.

La formalización del archivo LICENSE del repositorio conjunto requiere confirmar los derechos y autorizaciones de las contribuciones.

La presente actualización no introduce una nueva concesión de licencia.

## 12. Documentación científica

- [Arquitectura](ARCHITECTURE.md).
- [Fundamentos](MATHEMATICAL_FOUNDATIONS.md).
- [Entornos](ENVIRONMENTS.md).
- [Documento maestro IX](convergence/phase_ix/PHASE_IX_MASTER_DOCUMENT.md).
- [Registro de teoremas](convergence/phase_ix/THEOREM_REGISTRY.md).
- [Clausura científica](convergence/phase_ix/SCIENTIFIC_CLOSURE.md).
- [Problemas abiertos](convergence/phase_ix/OPEN_PROBLEMS.md).
- [Reproducibilidad](convergence/phase_ix/REPRODUCIBILITY_INDEX.md).
- [Investigación del cuarto factor](convergence/phase_ix/FOURTH_FACTOR_RESEARCH.md).
- [README histórico](convergence/phase_ix/historical/README.md).
- [STATUS histórico](convergence/phase_ix/historical/STATUS.md).
- [Manifiesto histórico](convergence/phase_ix/historical/MANIFEST.txt).
- [Historial de cambios](CHANGELOG.md).

---

Consolidación técnica verificada dentro de su alcance.

Investigación científica abierta.

