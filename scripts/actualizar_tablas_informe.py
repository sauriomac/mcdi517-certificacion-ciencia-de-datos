"""Regenera las tablas LaTeX desde las salidas del notebook."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'sumativas/S1/Informe/tablas_generadas'
OUT.mkdir(exist_ok=True)

def escape(value):
    if pd.isna(value): return '--'
    if isinstance(value, float):
        value = f'{value:,.4f}'.rstrip('0').rstrip('.').replace(',', '@').replace('.', ',').replace('@', '.')
    text = str(value)
    return ''.join({'&':r'\&','%':r'\%','_':r'\_','#':r'\#','$':r'\$','{':r'\{','}':r'\}'}.get(c,c) for c in text)

def table(name, title, columns, widths):
    df = pd.read_csv(ROOT / 'outputs/tables' / f'{name}.csv')[list(columns)]
    spec = ''.join(r'>{\raggedright\arraybackslash}p{' + str(w) + 'cm}' for w in widths)
    head = ' & '.join(escape(v) for v in columns.values()) + r' \\'
    lines = [r'\begingroup\singlespacing\footnotesize', r'\setlength{\tabcolsep}{3pt}',
             r'\begin{longtable}{'+spec+'}',r'\caption{'+escape(title)+r'}\\',
             r'\toprule',head,r'\midrule\endfirsthead',r'\toprule',head,r'\midrule\endhead',
             r'\bottomrule\endfoot']
    lines += [' & '.join(escape(v) for v in row)+r' \\' for row in df.itertuples(index=False,name=None)]
    lines += [r'\end{longtable}',r'\noindent Fuente: \texttt{'+escape(name+'.csv')+r'}.',r'\endgroup']
    (OUT/f'{name}.tex').write_text('\n'.join(lines)+'\n')

table('hmda_diagnostico_dimensiones','Dimensiones y coincidencias por año',{'year':'Año','rows':'Filas','columns':'Columnas','exact_repeat_rows':'Repeticiones'},[2,3,3,4])
table('hmda_tecnica_criterio_efecto','Técnica, criterio y efecto observado',{'tecnica':'Técnica','criterio':'Criterio','efecto':'Efecto'},[3.3,4.2,6.5])
table('hmda_sensibilidad_duplicados','Sensibilidad de coincidencias exactas en 2023',{'escenario':'Escenario','n':'Solicitudes','denegadas':'Denegadas','tasa_pct':'Tasa (%)'},[4.5,3,3,3])
table('hmda_sensibilidad_extremo','Sensibilidad del ingreso y de la correlación en 2023',{'escenario':'Escenario','media_ingreso_usd':'Media (USD)','mediana_ingreso_usd':'Mediana (USD)','pearson':'Pearson','spearman':'Spearman'},[3.4,3.1,2.6,2.2,2.2])
table('hmda_condicionamiento','Condicionamiento de la matriz numérica',{'matriz':'Matriz','n':'Casos completos','kappa':'Número de condición'},[5,4,5])
table('hmda_diagnostico_numerico_2023','Diagnóstico numérico de 2023',{'variable':'Variable','no_convertibles':'No convertibles','finitos':'Finitos','error_abs_max_float32':'Error máximo float32'},[4,3,3,4])
table('hmda_acciones_2023','Distribución de acciones en 2023',{'action_taken':'Acción HMDA','cantidad':'Solicitudes','porcentaje':'Porcentaje'},[4,4,4])
table('hmda_descriptivos','Resumen descriptivo de 2023: montos en USD e ingreso en miles de USD',{'Unnamed: 0':'Variable','count':'N','mean':'Media','50%':'Mediana','max':'Máximo'},[3.3,1.5,3.4,2.5,3.5])
table('hmda_bootstrap_cluster','Tasas históricas e intervalos exploratorios por institución: 2.000 réplicas',{'atributo':'Atributo','grupo':'Grupo','n':'N','instituciones':'Inst.','tasa_pct':'Tasa (%)','ic_inf_pct':'LI (%)','ic_sup_pct':'LS (%)'},[2.9,3.7,1.3,1.1,1.6,1.6,1.6])
table('hmda_calidad_final','Calidad antes y después en desarrollo 2023',{'etapa':'Etapa','variable':'Variable','faltantes':'Faltantes','completitud_pct':'Completitud (%)','validos_total_pct':'Válidos / total (%)'},[1.6,4.2,2.1,3,3])
table('hmda_export_manifest','Conjuntos exportados por año',{'year':'Año','tipo':'Conjunto','filas':'Filas','columnas':'Columnas'},[2,3,4,4])
print('Tablas actualizadas:', len(list(OUT.glob('*.tex'))))
