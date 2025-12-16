def calcularMedia():
    
    primeiroTrim = float(input('Digite a nota do seu primeiro trimestre: '))
    segundoTrim = float(input('Digite a nota do seu segundo trimestre: '))
    terceiroTrim = float(input('Digite a nota do seu terceiro trimestre: '))
    
    mediaSimples = (primeiroTrim + segundoTrim + terceiroTrim) / 3
    
    print(f'\nA media das notas apresentadas é {mediaSimples:.1f}')

calcularMedia()
