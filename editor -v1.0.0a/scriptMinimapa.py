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
obj = controller.owner
scl = GameLogic.getSceneList()
gdict = GameLogic.globalDict

def myMap():
	for sc in scl:
		if sc.name == "hud_engine":
			# 8 * px / 360
			px = float(gdict['px'])/45
			py = float(gdict['py'])/45
			
			sc.objects['eixo_hud'].localPosition = [px, py, 0]
			sc.objects['cursor_hud'].localOrientation = gdict['rot']
	
	if "RenderToTexture" in obj:
		obj["RenderToTexture"].refresh(True)
	
	else:		
		import VideoTexture
		for sc in scl:
			if sc.name == "hud_engine":
				
				objList = sc.objects
				camName = 'cam_hud'
				cam = objList[camName]
				matID = VideoTexture.materialID(obj, "MA" + obj['material'])				
				renderToTexture = VideoTexture.Texture(obj, matID)
				renderToTexture.source = VideoTexture.ImageRender(sc,cam)
				obj["RenderToTexture"] = renderToTexture
				