CERT-10B — Cardinalidad estacionaria del Código Viajer 44B
Estado: cierre matemático-computacional interno, CERT-10B.30. Revisión externa pendiente.
1. Definición y alcance
X = (Z/4Z)^24. Los nodos se numeran de 0 a 23. Las capas dirigidas, en orden de prioridad (la primera arista prevalece), son: contiguos i→i+1 (peso 1), i→i−1 (3); Suma 23 i→23−i (2); triángulo i→i+8 (i mod 4, sustituyendo 0 por 2); triángulo a cruz i+8→i+6 ((i+2) mod 4, sustituyendo 0 por 1); helicoidal i→i+3 ((i+1) mod 4). Índices módulo 24. Se excluyen lazos. Las variantes son las definidas en cert07.py y autonomous28.py. Se certifica el modelo recuperado, no una identificación física ni una reconstrucción externa del corpus.
Sea z_j(x)=i^{x_j}+Σ_{k→j}(1+w_kj)i^{x_k+w_kj}, donde i en esta fórmula es la unidad imaginaria. La regla local elige c que maximiza 4 Re(z_j i^{−c})−d4(c,x_j), con d4 distancia circular. F_j cambia únicamente el nodo j. Definimos F común = intersección de Fix(F_j), no el conjunto de puntos fijos de una composición arbitraria.
2. Lema de unicidad y simetría
Las proyecciones son enteras y las distancias están entre 0 y 2. Un empate entre candidatos exige igualdad de proyecciones y distancias. Dos candidatos distintos equidistantes son los laterales; sus proyecciones opuestas deben ser cero y su puntuación es −1. Si la proyección actual es no negativa, el candidato actual obtiene al menos 0; si es negativa, el opuesto obtiene al menos 2. Luego el máximo es único.
Para T_a(x)=x+a·1, z_j(T_a x)=i^a z_j(x); la distancia no cambia. Por unicidad, F_j T_a=T_a F_j. La acción es libre y cada órbita tiene un único representante x_0=0. Así |F común|=4N, donde N cuenta representantes estacionarios.
3. Recuento exacto
Cada factor f_j es el indicador de que la actualización local conserva x_j. N=Σ_{x:x_0=0} Π_j f_j(x). La eliminación de variables usa distributividad de suma y producto sobre enteros no negativos. La partición por valores de nodos es disjunta y exhaustiva. La propagación elimina únicamente valores sin soporte en alguna restricción, por lo que preserva todas las soluciones. El segundo motor bifurca sobre todos los valores restantes de una variable; una hoja de dominios unitarios compatible aporta uno, una contradicción aporta cero. Por inducción sobre el número de valores disponibles, la búsqueda terminada cuenta exactamente las soluciones. Ambos motores usan recuentos enteros; el límite total de representantes es 4^23, inferior a 2^63.
4. Resultados computacionales
Variante
Puntos fijos comunes
Representantes
C_base
4
1
Full_Ep43
230052
57513
Abl_no_S23
2532
633
Abl_no_Tri
404500
101125
Abl_no_Cross
1129244
282311
Abl_no_Helix
43368
10842
Add_only_S23
300112
75028
Add_only_Helix
551708
137927
Dos algoritmos coinciden según los registros B.26–B.29. B.30 reaudita los registros, no repite toda la búsqueda. Se verifican 348164 particiones originales, 20480 particiones autónomas (cinco variantes), tres resultados autónomos no particionados registrados en autonomous28.json y 676608 configuraciones locales con máximo único. Las ocho topologías coinciden exactamente en aristas y pesos entre implementaciones.
5. Contrastes condicionados
Full menos la ablación correspondiente: Suma 23 +227520 (razón 19171/211); helicoidal +186684 (19171/3614); triángulo −174448 (57513/101125); cruz −899192 (57513/282311). Son contrastes exactos de cardinalidad, no efectos universales de cada capa. La prioridad de aristas puede cambiar pesos efectivos cuando se elimina una capa.
6. Límites y gobernanza
No se prueba estabilidad, tamaños de cuencas, ausencia de ciclos, convergencia global, ni equivalencia con puntos fijos de un barrido compuesto. No se prueba correspondencia física con TRCG ni con PP. Independencia algorítmica interna, no revisión externa. No se ha vuelto a cotejar un fichero original autónomo del Episodio 44 en B.30. Nivel II retenido; Nivel III abierto; λ reservado al 4.º Factor; v1.6 y v1.7 aisladas; Episodio 44 intacto.
