######################################################################################
#    - Projeto: Game de Caminhão de Ziga Multimedia no Youtube                       #
#    - Game Truck Trigger - Gatilho sobre Rodas                                      #
#    - Desenvolvido inicialmente por Josiel Soares                                   #
#    - Website Pessoal do Josiel: http://zigamultimedia.tech                         #
#    - Contato Profissional: zigasistemas@gmail.com                                  #
#    - Termos de Licença: Creative Commons 0 - CC0 Esta licença permite livre acesso #
#    à este projeto, sem nenhuma garantia de que atende ás suas necessidades mas,    #
#    você pode editar, combinar, redesenhar todo este projeto que não há restrição   #
#    nenhuma, mas você não pode de forma alguma impedir que outras pessoas façam uso #
#    destes  mesmos direitos que aqui nesta licença lhe permite.                     #
#    MANTENHA este texto em todo inicio de seus códigos em Python.                   #
#                                                                                    #
######################################################################################


obj = ["locArvore", "locArvore", "locArvore", "locArvore"]

class Angle():
    
    def determinarAngle(self, numAngle):
        locVar = 1
        for ob in obj:
            if "locArvore" in ob:
                locVar = numAngle + 1
                numAngle = locVar
                print(locVar)
                #print(int(numAngle)*100)


if __name__ == "__main__":
    Angle().determinarAngle(0)
                
