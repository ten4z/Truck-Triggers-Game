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
from math import radians
cont = bge.logic.getCurrentController()
own = cont.owner
scn = own.scene
obj = scn.objects
scl = bge.logic.getSceneList()
tap = cont.sensors["tap"]

keyboard = bge.logic.keyboard
JUST_ACTIVATED = bge.logic.KX_INPUT_JUST_ACTIVATED
KEY_ACTIVE = bge.logic.KX_INPUT_ACTIVE

toggle_hud = cont.actuators["toggle_hud"]
'''
setCam = cont.actuators["setCam"]
addGui = cont.actuators["addGui"]
'''
#print(scl.scenes["inicio"]["Launcer"]["value"])

class Entrada():
	def __init__(self):		
		if tap.positive:			
			pass

	def compareHudGui(self):

		if  keyboard.events[bge.events.F10KEY] == JUST_ACTIVATED:
			cont.activate(toggle_hud)			

			if own["pausarGui"]:						
				for sc in scl:				
					if sc.name in ["gui", "hud_engine", "hud_view"]:
						print(sc.name)												
						sc.suspend()						
						own['espObj'] = False				
			else:				
				for sc in scl:
					if sc.name in ["gui", "hud_engine", "hud_view"]:
						sc.resume()
						own['espObj'] = True
			
	def pausarHudGui(self):
		self.compareHudGui()
		
	def comandoDeInterface(self):
		self.pausarHudGui()
			
def EntSaida():
	Entrada().comandoDeInterface()