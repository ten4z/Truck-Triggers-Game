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

import GameLogic

scene = GameLogic.getCurrentScene()
controller = GameLogic.getCurrentController()

obj = scene.objects
objeto = controller.owner
scl = GameLogic.getSceneList()
truck = obj['fisica_truck']


cam_direita = obj["cam_vd_direito"]	
cam_esquerda = obj["cam_vd_esquerdo"]

class DynamicGlass():
	def fun(self):
		for sc in scl:
			if sc.name == "inicio":
				cam_direita.visible = False
				cam_esquerda.visible = False

		if "RenderToTexture_Direito" and "RenderToTexture_Esquerda"  in objeto:				
			objeto["RenderToTexture_Direito"].refresh(True)
			objeto["RenderToTexture_Esquerda"].refresh(True)
		else:
			import VideoTexture				
			cam_direita.visible = True
			cam_direita.lens = 10
			ID_mat_direito = VideoTexture.materialID(objeto, "MA" + objeto['material_direito'])
			renderToTexture = VideoTexture.Texture(objeto, ID_mat_direito)
			renderToTexture.source = VideoTexture.ImageRender(scene, cam_direita)
			objeto["RenderToTexture_Direito"] = renderToTexture								
			cam_esquerda.visible = True		
			cam_esquerda.lens = 10
			ID_mat_esquerdo = VideoTexture.materialID(objeto, "MA" + objeto['material_esquerdo'])
			renderToTexture = VideoTexture.Texture(objeto, ID_mat_esquerdo)
			renderToTexture.source = VideoTexture.ImageRender(scene, cam_esquerda)
			objeto["RenderToTexture_Esquerda"] = renderToTexture		
		
def EspRetro(self):
	DynamicGlass().fun()
