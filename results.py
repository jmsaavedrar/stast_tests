import pandas as pd
from scipy import stats

# Load all sheets
bs = pd.read_excel('/Users/jsaavedr/Downloads/docexplore_results.xlsx', sheet_name='big_square') 
bn = pd.read_excel('/Users/jsaavedr/Downloads/docexplore_results.xlsx', sheet_name='big_non_square') 
ss = pd.read_excel('/Users/jsaavedr/Downloads/docexplore_results.xlsx', sheet_name='small_square') 
sn = pd.read_excel('/Users/jsaavedr/Downloads/docexplore_results.xlsx', sheet_name='small_non_square') 
#, sheet_name='big_square')
bs_total = bs['n_queries'].to_numpy().sum()
bn_total = bn['n_queries'].to_numpy().sum()
ss_total = ss['n_queries'].to_numpy().sum()
sn_total = sn['n_queries'].to_numpy().sum()

print(bs)
print([bs_total, bn_total, ss_total, sn_total])

bs_curi = bs['Curi'].to_numpy().mean()
bs_idoc = bs['iDoc'].to_numpy().mean()
bs_s3doc = bs['S3Doc NMS 0.2'].to_numpy().mean()
print(' {} {}  {} '.format(bs_curi, bs_idoc, bs_s3doc))
# Access a specific sheet by its name
#bs = all_sheets['big_square']

datos = ss['S3Doc NMS 0.2'].to_numpy()
estadistico, p_valor = stats.shapiro(datos)

print('Estadístico W: {estadistico:.4f}')
print('P-valor: {p_valor:.4f}')

if p_valor > 0.05:
    print('normal')
# # Loop through all sheets
# for sheet_name, df in all_sheets.items():
#     print(f"Sheet name: {sheet_name}")
#     print(df.head())



# Generamos datos de muestra (distribución normal)


# Aplicamos el test de Shapiro-Wilk
estadistico, p_valor = stats.shapiro(datos)

print(f"Estadístico W: {estadistico:.4f}")
print(f"P-valor: {p_valor:.4f}")


g1 = sn['Curi'].to_numpy()
g2 = sn['S3Doc NMS 0.2'].to_numpy()
# 1. T-Test (Assumes normality)
print('means g1 = {} g2 = {}'.format(g1.mean(), g2.mean()))
t_stat, p_val_t =  stats.ttest_rel(g1, g2, alternative = 'greater')
print(f"tt p-value: {p_val_t:.4f}")

t_stat, p_val_w =  stats.wilcoxon(g1, g2)
print(f"Wilcoxon p-value: {p_val_w:.4f}")

estadistico, p_valor = stats.shapiro(g2)
print(p_valor)