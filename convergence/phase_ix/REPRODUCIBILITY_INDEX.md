# Índice de reproducibilidad

Ejecuciones satisfactorias registradas en auditorías previas (no verificadas de nuevo al redactar este archivo).

| Campaña | Run GitHub | Evidencia en repositorio |
|---|---|---|
| V | [46482814623](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46482814623) | convergence/phase_v/ |
| VI | [46257317457](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46257317457) | Archivos apicales en convergence/ |
| CERT10B30 | [46366333220](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46366333220) | convergence/cert10b/CERT10B30.zip |
| CERT10C08 | [46405216764](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46405216764) | convergence/cert10c/CERT10C08.zip |
| VIII | [46464568824](https://github.com/javier-viajer/trgc-codigo-viajer-spec/actions/runs/46464568824) | convergence/phase_viii/FASE_VIII_ENTREGA.zip |

## Cobertura registrada
B30: 153 entradas de manifiesto; C08: 14 externas y 47 internas; 665380 clases, 2661520 estados acumulados por arquitectura, 15969120 comprobaciones locales, 47907360 perturbaciones clasificadas, 192000 trayectorias archivadas. VI: 21600 trayectorias, 20024 satisfacen tolerancia, 1576 no resueltas. VIII: 210 regímenes de separación espectral.

## Protocolo
1. Fijar commit y descargar paquete original.
2. Verificar manifiestos antes de ejecutar.
3. Ejecutar workflow correspondiente en copia independiente, conservar logs y versiones.
4. Comparar resultados exactos o tolerancias declaradas; no confundir auditoría de registros con regeneración completa.
5. Archivar artefactos antes de su caducidad; conservar fallos y discrepancias.

Pendiente: cotejo completo de ZIP remotos B30/C08, validación independiente de intervalos y repetición integral de campañas no regeneradas.

## Gobernanza

Nivel II retenido; Nivel III abierto; λ reservado al cuarto factor. Episodio 44 congelado; v1.6 y v1.7 aisladas. Sin reescalados post hoc ni ascenso automático.
