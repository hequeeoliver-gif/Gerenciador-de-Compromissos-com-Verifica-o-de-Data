compromissos = []
datas = []
opção = ""
vali_da = [False,False]
while opção == "não":
    compromisso = input("descreva o compromisso ")
    while compromisso == "":
        compromisso = input("descrição invalida escreva novamente ")
    
    compromissos.append(compromisso)
    
    data = input("diga quando o compromisso ocorrera em estrutura DD/MM/AAAA ")
    separar = data.split('/')

    if separar[0] >= 1 or separar[0] <= 31:
            vali_da[0] = True
    
    if separar[1] >= 1 or separar[1] <= 12:
            vali_da[1] = True
    
    while vali_da[0] == False or vali_da[1] == False:
        vali_da = [False,False,False]
        data = input("data invalida digite novamente ")
        separar = data.split('/')
        if separar[0] >= 1 or separar[0] <= 31:
            vali_da[0] = True
    
        if separar[1] >= 1 or separar[1] <= 12:
            vali_da[1] = True

    datas.append(data)

    opção = input("deseja adcionar um outro compromisso? ")

for i in range(len(compromissos)):
    print("compromisso: ",i + 1,"\n",compromissos[i],"\ndata: ",datas[i])

    