# Fase IX — Documento maestro

Fecha: 2026-11-30. Estado: propuesta de consolidación interna, no certificación externa.

## Alcance
Pirámide-Parábola (PP): simplex de masa fija de dimensión 275; Código Viajer (CV): Z₄²⁴; TRCG experimental: R⁴⁶ × S¹. El marco común (V,R,Ω,U,G) distingue nodos, relaciones, estados, operadores y simetrías. No se afirma equivalencia física ni conjugación global.

## Síntesis por fases
| Fase | Resultado | Límite |
|---|---|---|
| I | Fundamentos y simetrías | Fuente de 264 triples pendiente |
| II | Equilibrios y estabilidad | Casos críticos abiertos |
| III | Lyapunov y convergencia | Operador autónomo, hipótesis explícitas |
| IV | Cuencas triangulares | Separatrices heterogéneas parciales |
| V | Inyectividad y colisiones | Certificación de casos concretos |
| VI | Dominancia apical | No universal |
| VII | Correspondencias y espectro | No equivalencia global |
| VIII | Marco relacional y recurrencia | Transferencias condicionadas |
| IX | Auditoría y síntesis | Clausura interna provisional |

## Correspondencias
Para R simétrica positiva de diagonal nula y masa C₀, Φ=(1−μ)R+μN(M), Mᵢⱼ=(gᵢvᵢgⱼvⱼ)^γ. El operador de referencia coincide si α=μ y wᵢ=gᵢ^γ. No incluye automáticamente la dinámica híbrida.

Qᵢⱼ(x)=exp(iπ(xⱼ−xᵢ)/2) identifica exactamente las órbitas de traslación global de CV. El modo B desciende al cociente por equivariancia. La simetrización real pierde orientación. Un entrelazamiento hacia un operador con Lyapunov estricto colapsa los ciclos discretos.

En TRCG, z'=L_c z y θ'=θ+(1+q)ψ_c(z) módulo 2π. Si ρ(L_c)<1, S(z)=Σₙψ_c(L_cⁿz) converge y H_q(z,θ)=(z,θ+(1+q)S(z)) conjuga el sistema con (L_c z,θ). Esto no identifica q con λ ni elimina efectos sobre observables de fase fijados.

## Lectura y trazabilidad
Consultar [registro](THEOREM_REGISTRY.md), [clausura](SCIENTIFIC_CLOSURE.md), [problemas abiertos](OPEN_PROBLEMS.md), [reproducción](REPRODUCIBILITY_INDEX.md) y [cuarto factor](FOURTH_FACTOR_RESEARCH.md). Los documentos originales de convergence/ prevalecen para hipótesis y demostraciones completas.

## Gobernanza

Nivel II retenido; Nivel III abierto; λ reservado al cuarto factor. Episodio 44 congelado; v1.6 y v1.7 aisladas. Sin reescalados post hoc ni ascenso automático.
