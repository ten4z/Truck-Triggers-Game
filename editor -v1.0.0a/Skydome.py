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

ceu = obj["malhaFirmamento"]
gdict = bge.logic.globalDict

class Firmamento():
	def atualizarOCeu(self):		


		obj['axisSky'].localOrientation = gdict['camOri']
		
		if own["tmpTextura"] >= 0:
			pass

			


		if own["tmpTextura"] >= 0.9:
			own["numTextura"] += 1
			
			ceu.replaceMesh("f" + str(own["numTextura"]))
			
			own["tmpTextura"] = 0
		if own["numTextura"] < 0 or own["numTextura"] >= 5:
			own["numTextura"] = 0
		

def Show():
	Firmamento().atualizarOCeu()


