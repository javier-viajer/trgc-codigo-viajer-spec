CERT-10B — Reproducción y auditoría
Conservar CERT10B30.zip completo, extraer en un directorio de trabajo y ejecutar desde él. No editar las bases originales. Requisitos: Python 3, numpy, numba, networkx (y scipy para programas históricos que lo importen). Las versiones de la auditoría B.30 constan en environment30.json.
sha256sum -c CERT10B30_SHA256.txt
python audit30.py
La auditoría abre las dos bases en modo solo lectura, comprueba integridad, identificadores completos, cotas enteras, hashes de fuentes originales, colas vacías, igualdad de cardinalidades y reconstrucción de topologías y máximos únicos. Escribe audit30.json; no recalcula exhaustivamente las cardinalidades. Para una reproducción nueva del segundo motor, en una copia de trabajo, eliminar únicamente autonomous29.sqlite y ejecutar python persist29.py Full_Ep43 20 repetidamente hasta completed=4096; repetir para Abl_no_Cross, Abl_no_Tri, Add_only_S23, Add_only_Helix. Para las otras tres variantes ejecutar el siguiente código desde el directorio extraído:
from autonomous28 import build, dfs
import numpy as np
for name in ['C_base','Abl_no_S23','Abl_no_Helix']:
    s,t,o,_=build(name)
    d=np.full(24,15,np.uint8); d[0]=1
    print(name,4*dfs(d,s,t,o))
Comparar con CERT10B_THEOREM.md y audit30.json. La primera compilación Numba puede tardar. Los tiempos históricos no son garantías. El motor original se conserva con sus registros y manifiestos históricos; no ejecutar los scripts históricos de persistencia sobre la base final si se desea preservar su huella.
Para GitHub: colocar los dos documentos y el paquete completo bajo convergence/cert10b/ del repositorio de convergencia, como propuesta de organización; no sustituir los archivos congelados del Episodio 44. El ZIP conserva la evidencia completa. La auditoría no es un certificado formal verificable por un asistente de pruebas ni una revisión externa.
