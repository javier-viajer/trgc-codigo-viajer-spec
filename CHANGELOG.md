# HISTORIAL DE CAMBIOS

## TRCG — Código Viajer

Este documento registra las intervenciones científicas, técnicas y documentales relevantes del repositorio.

No asigna retrospectivamente versiones de software a campañas que no fueron publicadas como versiones independientes.

## RT07.3 — Consolidación documental

Fecha: 2026-12-01.

### Actualizado

- README.md.
- STATUS.md.
- CHANGELOG.md.

### Incorporado

- Estado actualizado del programa de restauración.
- Registro de verificaciones RT03–RT06.
- Resultados de la integración continua científica.
- Referencias a ejecuciones verificadas.
- Descripción de la estructura real del repositorio.
- Distinción entre demostración, certificación y verificación numérica.
- Limitaciones científicas pendientes.
- Política de conservación de evidencias.
- Situación de licencia del repositorio conjunto.

### Preservado

- Documentación científica de la Fase IX.
- Operadores originales.
- Certificados históricos.
- Resultados numéricos históricos.
- Campañas congeladas.
- Versiones experimentales aisladas.
- Gobernanza científica.

No se introducen cambios funcionales en los modelos.

La auditoría final RT07.4 permanece pendiente.

## RT06 — Integración continua científica

Fecha: 2026-12-01.

### Incorporado

- Controlador integrado de verificación.
- Workflow permanente RT06.
- Ejecución coordinada de seis bloques de pruebas.
- Informes estructurados.
- Manifiestos SHA-256.
- Verificación de dependencias.
- Controles de integridad histórica.
- Artefactos de evidencias.

### Resultados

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

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46621367290

La integración continua no sustituye la demostración matemática ni la auditoría externa.

## RT05-D — Inyectividad y recuperabilidad

Fecha: 2026-12-01.

### Incorporado

- tests/test_injectivity_rt05d.py
- .github/workflows/rt05d-injectivity.yml

### Verificado

- Consistencia de resultados de inyectividad.
- Controles de no inyectividad.
- Recuperabilidad dentro de los regímenes establecidos.
- Integridad de las fuentes históricas.

Resultado integrado: 126 pruebas superadas.

No se afirma inyectividad o recuperabilidad universal.

## RT05-C — Lyapunov y estabilidad

Fecha: 2026-12-01.

### Incorporado

- tests/test_stability_rt05c.py
- .github/workflows/rt05c-stability.yml

### Verificado

- Monotonía de Lyapunov.
- Equilibrios de soporte reducido.
- Estabilidad local.
- Espectros tangentes.
- Umbrales de estabilidad.
- Equilibrios de soporte superior.
- Selecciones de Perron.
- Coexistencia de atractores.
- Controles negativos.

Resultado integrado: 184 pruebas superadas.

Los resultados permanecen sujetos a sus hipótesis matemáticas.

## RT05-B — Simetrías y espacios cociente

Fecha: 2026-12-01.

### Incorporado

- tests/test_symmetry_rt05b.py
- .github/workflows/rt05b-symmetry.yml

### Verificado

- Composición de simetrías.
- Rotaciones.
- Permutaciones estratificadas.
- Órbitas.
- Equivariancia.
- Proyecciones invariantes.
- Reconstrucción.
- Colisiones y pérdida de información.

Resultado: 163 pruebas superadas.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46613836787

## RT05-A — Operadores e invariantes

Fecha: 2026-12-01.

### Incorporado

- tests/test_canonical_operator_rt05a.py
- .github/workflows/rt05a-operators.yml

### Verificado

- Correspondencia entre operadores.
- Conservación de masa relacional.
- Normalización.
- Escalado.
- Equilibrios homogéneos.
- Equivarianza.
- Controles negativos.

Resultado: 127 pruebas superadas.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46612168079

## RT04-C — Verificación del motor dinámico

Fecha: 2026-12-01.

### Incorporado

- tests/test_dynamics_rt04c.py
- .github/workflows/rt04c-dynamics.yml

### Verificado

- Geometría nodal.
- Topología de relaciones.
- Simetría rotacional.
- Acoplamiento dinámico.
- Evolución de trayectorias.
- Estabilidad e inestabilidad.
- Neutralidad angular.
- Umbrales espectrales.

Resultado acumulado RT04-B y RT04-C:

87 pruebas superadas.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46610667557

## RT04-B — Corrección del jacobiano angular

Fecha: 2026-12-01.

### Corregido

- dynamics/jacobian_47d.py

Se incorporó el tratamiento de diferencias angulares mediante la diferencia principal, evitando errores artificiales en los saltos de representación modular.

### Incorporado

- tests/test_jacobian_rt04b.py
- .github/workflows/rt04b-jacobian.yml

### Verificado

35 pruebas específicas.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46609172954

La corrección no modifica las ecuaciones del motor dinámico.

Su validez numérica requiere perturbaciones compatibles con la identificación angular local.

## RT04-A — Recuperación de archivos científicos

### Recuperado

- convergence/injectivity_closure_audit.py
- convergence/injectivity_closure_results.json
- convergence/kkt_injectivity_audit.py
- convergence/kkt_injectivity_results.json

### Incorporado

- RT04A_RECOVERY.zip
- .github/workflows/rt04a-recovery.yml

La recuperación se realizó mediante un procedimiento de integridad y preservación de archivos históricos.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46523843885

No se modificaron los resultados originales recuperados.

## RT03 — Normalización del entorno científico

### Incorporado

- requirements.txt
- requirements-dev.txt
- ENVIRONMENTS.md
- .github/workflows/rt03-environment.yml

### Verificado

- Dependencias generales.
- Consistencia del entorno.
- Importación de bibliotecas científicas.
- Ejecución de pruebas de entorno.
- Separación de configuraciones históricas.

Resultado: 7 pruebas de entorno superadas.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46521430573

Los entornos históricos se conservan sin modificación.

## Consolidación documental IX

Fecha: 2026-11-30.

### Incorporado

- Seis documentos de síntesis científica.
- Tres documentos generales.
- Registro de resultados.
- Registro de teoremas.
- Delimitación de la clausura científica.
- Índice de reproducibilidad.
- Problemas abiertos.
- Programa CERT-λ.

### Preservado

- Operadores.
- Certificados originales.
- Campañas congeladas.
- Versiones aisladas.
- Documentación histórica.

Evidencia:

https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46510175907

## Antecedentes científicos registrados

### Fases I–V

- Fundamentos relacionales.
- Equilibrios.
- Convergencia.
- Cuencas.
- Inyectividad.
- Recuperabilidad.

### Fase VI

- Dominancia apical.
- Verificaciones matemáticas.
- Contrastes estadísticos.

### CERT10B30

- Clasificación discreta.
- Estacionariedad.
- Auditorías reproducibles.

### CERT10C08

- Recuperación.
- Recurrencia.
- Componentes invariantes.
- Clausura delimitada.

### Fases VII–VIII

- Correspondencias.
- Separación de modelos.
- Certificación espectral.
- Verificaciones de consistencia.

### Fase IX

- Auditoría.
- Síntesis científica.
- Registro de resultados.
- Problemas abiertos.
- Investigación del cuarto factor.

Este resumen no sustituye el historial de commits ni los documentos originales.

## Investigación independiente del Código Viajer

RT01, RT02, RT07.1 y RT07.2 corresponden al repositorio independiente:

https://github.com/javier-viajer/codigo-viajer-spec

Sus intervenciones se registran en su propio historial de cambios.

No se trasladan automáticamente al repositorio conjunto.

## Intervenciones pendientes

- RT07.4: auditoría técnica final.
- Conservación permanente de evidencias.
- Formalización de la licencia conjunta.
- Recuperación de la fuente auténtica de los 264 triples.
- Ampliación de verificaciones científicas.
- Desarrollo del programa CERT-λ.
- Auditoría científica externa.
- Validación física.

## Política de cambios

Toda modificación significativa debe identificar:

- Archivos afectados.
- Motivación.
- Alcance.
- Resultados.
- Evidencias.
- Limitaciones.
- Efectos sobre resultados anteriores.

Las campañas congeladas no deben modificarse.

Las nuevas verificaciones deben distinguirse de las evidencias históricas.

No se permite recalibrar retrospectivamente los resultados para obtener una conclusión previamente deseada.

## Gobernanza

Nivel II retenido.

Nivel III abierto.

λ reservado al cuarto factor.

Episodio 44 congelado.

Versiones experimentales v1.6 y v1.7 aisladas.

Sin reescalados post hoc.

Sin ascenso automático.

Sin equivalencias impuestas.

La convergencia debe constituir una conclusión demostrada.

## Referencias

- [README](README.md).
- [STATUS](STATUS.md).
- [Entornos científicos](ENVIRONMENTS.md).
- [Arquitectura](ARCHITECTURE.md).
- [Fundamentos matemáticos](MATHEMATICAL_FOUNDATIONS.md).
- [Documento maestro IX](convergence/phase_ix/PHASE_IX_MASTER_DOCUMENT.md).
- [Registro de teoremas](convergence/phase_ix/THEOREM_REGISTRY.md).
- [Problemas abiertos](convergence/phase_ix/OPEN_PROBLEMS.md).
- [Reproducibilidad](convergence/phase_ix/REPRODUCIBILITY_INDEX.md).

---

La restauración técnica preserva la autonomía, trazabilidad y apertura científica del programa de investigación.

