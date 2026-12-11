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
owner = cont.owner 
scn = owner.scene
obj = scn.objects


class groundObjCollide():
    def callback_three(self, object, point, normal):
        #print('Hit by %r at %s with normal %s' % (object.name, point, normal))
        print("Colide with "+ object.name)
        '''
        if object.name == "RFD":
            obj['RFD'].applyMovement([0,0, -0.001], True)   
        elif obj['RFD'].getDistanceTo(owner) <= 0.00125:
            obj['RFD'].applyMovement([0,0,0.001], True)
        '''
        

     

    def callback_one(self, object):
        print('Hit by %r' % object.name)

    def register_callback(self, controller):
        controller.owner.collisionCallbacks.append(self.callback_three)
        controller.owner.collisionCallbacks.append(self.callback_one)

def detect():
    groundObjCollide().register_callback(cont)



