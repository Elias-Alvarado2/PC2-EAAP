#EAAP
#5. Salario mensual
salariodiario=500
diastrabajados=22

salariobruto=salariodiario*diastrabajados

descuentoseguro=salariobruto*0.10
descuentoahorro=salariobruto*0.05

salarioneto=salariobruto-(descuentoahorro+descuentoseguro)
print('Salario bruto:', salariobruto)
print('Descuento por seguro:',descuentoseguro)
print('Descuento por ahorro:', descuentoahorro)
print('Salario neto:',salarioneto)