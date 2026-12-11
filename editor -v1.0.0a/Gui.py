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

import bge
cont = bge.logic.getCurrentController()
own = cont.owner
scn = own.scene
obj = scn.objects

gdict = bge.logic.globalDict
sp = cont.actuators['set_ponteiro']
pv = cont.actuators['ponteiro_velocidade']

class Gui():
    def indicador_de_velocidade(self):
        obj['txt_velocidade'].resolution = 5   
        v =  int(gdict['velocidade'])
        obj['ponteiro']['velocidade'] = v
        obj['txt_velocidade']['Text'] = str(v) + " km/h"
        sp.value = str(v)
        cont.activate(sp)        
        cont.activate(pv)    
 
def panel():
    Gui().indicador_de_velocidade()