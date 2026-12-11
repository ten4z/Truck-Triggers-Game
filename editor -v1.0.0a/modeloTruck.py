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
import time
cont = bge.logic.getCurrentController()
own = cont.owner
scn = own.scene 
obj = scn.objects 
tap = cont.sensors["tap"]

keyboard = bge.logic.keyboard
JUST_ACTIVATED = bge.logic.KX_INPUT_JUST_ACTIVATED
KEY_ACTIVE = bge.logic.KX_INPUT_ACTIVE
numTruck = cont.actuators["numTruck"]

class selecionarTruck():
	def escolha(self):
		if own["truck"] <= 0:		
			own["truck"] = 6
		elif own["truck"] > 6:
			own["truck"] = 1
		if keyboard.events[bge.events.F6KEY] == JUST_ACTIVATED:
			own["truck"] += 1
			
		self.determinarTruck()

	def determinarTruck(self):
	
		if own["truck"] == 1:
			obj["chassi"].replaceMesh("chassi")
		elif own["truck"] == 2:
			obj["chassi"].replaceMesh("truck2")
		elif own["truck"] == 3:
			obj["chassi"].replaceMesh("truck3")
		elif own["truck"] == 4:
			obj["chassi"].replaceMesh("truck4")
		elif own["truck"] == 5:
			obj["chassi"].replaceMesh("truck5")
		elif own["truck"] == 6:
			obj["chassi"].replaceMesh("truck6")

	
		

def selecione():
	selecionarTruck().escolha()


