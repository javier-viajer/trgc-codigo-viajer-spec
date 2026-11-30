# Registro de resultados

Registro de síntesis, no sustituto de las pruebas originales. A: analítico; C: computacional exacto; I: intervalar; E: estadístico. Las rutas son relativas a convergence/.

| ID | Enunciado y condiciones | Tipo | Fuente |
|---|---|---|---|
| T01 | 24 nodos, matriz simétrica sin diagonal: 276 aristas; masa positiva fija: dimensión 275 | A | CANONICAL_OPERATOR_CORRESPONDENCE.md |
| T02 | Permutaciones que conservan pesos positivos con μ>0 son exactamente las simetrías universales del operador PP | A | CANONICAL_OPERATOR_CORRESPONDENCE.md |
| T03 | Equilibrios por soporte: Aᵢpᵢ^α(1−pᵢ)=K, Σpᵢ=1; γ<1 unicidad por soporte | A | HIGHER_SUPPORT_EQUILIBRIA.md |
| T04 | L=ρ(R)/[Σᵢ<ⱼ Rᵢⱼ^(1+1/γ)/(gᵢgⱼ)]^(γ/(γ+1)) aumenta estrictamente en cambios efectivos | A | CANONICAL_LYAPUNOV_FUNCTION.md |
| T05 | Convergencia individual del operador autónomo con pesos positivos, parámetros fijos, 0<μ≤1 y γ>1; no unicidad universal | A | GLOBAL_RELATIONAL_CONVERGENCE.md |
| T06 | Umbral interno homogéneo γ=m/(m−2), m≥3; estabilidad exterior requiere hipótesis adicionales; igualdad crítica abierta | A | REDUCED_SUPPORT_STABILITY.md |
| T07 | Inyectividad triangular bajo hipótesis del documento original | A | TRIANGULAR_GLOBAL_INJECTIVITY.md |
| T08 | Signos opuestos de determinante en puntos regulares de dominio abierto conectado excluyen inyectividad continua global; aplicaciones concretas intervalares | A/I | TOPOLOGICAL_NONINJECTIVITY_THEOREM.md |
| T09 | Ponderación apical favorable en protocolo VI; no atracción universal | A/E | APICAL_MATHEMATICAL_RESULTS.md |
| T10 | 665380 clases estacionarias acumuladas en ocho arquitecturas del modo B | C | cert10b/CERT10B_THEOREM.md |
| T11 | Cuatro componentes recurrentes cerradas, 48 estados; no exhaustividad | C/A | cert10c/CERT10C_CLOSURE.md |
| T12 | Q(x)=Q(y) iff y−x es constante módulo 4; descenso del modo B | A | cert10c/CERT10C_CLOSURE.md |
| T13 | Identidad PP y referencia si α=μ, wᵢ=gᵢ^γ | A | CANONICAL_OPERATOR_CORRESPONDENCE.md |
| T14 | No homeomorfismo global entre espacios finito, 275D y 47D | A | PHASE_IX_MASTER_DOCUMENT.md |
| T15 | En segmento homogéneo de suma de filas constante, Φ(R*+tE)=R*+(1−μ)tE; entrelazamiento si L_cu=(1−μ)u | A condicionado | PHASE_IX_MASTER_DOCUMENT.md |
| T16 | q eliminable por conjugación de fase si ρ(L_c)<1 y ψ localmente Lipschitz, ψ(0)=0 | A condicionado | PHASE_IX_MASTER_DOCUMENT.md |

## Restricciones
Un entrelazamiento hF=Gh transfiere puntos fijos y periodicidad (el periodo puede reducirse); continuidad en el límite transfiere convergencia. Inyectividad conserva periodos; homeomorfismo da conjugación. Simetría no implica atracción. El criterio de orientación exige continuidad e hipótesis de invariancia de dominio; el cociente requiere además control del lugar libre. No se afirma certificación formal por asistente de pruebas.

## Gobernanza

Nivel II retenido; Nivel III abierto; λ reservado al cuarto factor. Episodio 44 congelado; v1.6 y v1.7 aisladas. Sin reescalados post hoc ni ascenso automático.
