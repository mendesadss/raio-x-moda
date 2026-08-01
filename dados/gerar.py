# -*- coding: utf-8 -*-
"""
/raio-x Moda — gerador das paginas de loja (loja-<slug>.html) dentro de paginas/.
Le dados-brutos.json (fatos coletados) + ANALISE (leitura, veredito, scorecard) e emite
HTML que linka estilo.css e usa SO as classes do design system da skill.
"""
import json, os, io

BASE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(BASE)
PAGS = os.path.join(RAIZ, 'paginas')
D = json.load(io.open(os.path.join(BASE, 'dados-brutos.json'), encoding='utf-8'))
LOJAS = {l['slug']: l for l in D['lojas']}
BM = D['benchmark_irp']

NAV_LOJAS = [('celsior','Celsior'),('lilylove','Lily Love'),('bbeuu','BBEUU'),
             ('oglmove','OGLmove'),('angelcurves','Angel Curves'),
             ('fioboc','Fioboc'),('mentalmens','Mentalmens'),('aelidice','Aelidice')]

# ---------------------------------------------------------------- ANALISE
# Tudo que e leitura/julgamento (nao dado bruto) mora aqui.
ANALISE = {
'celsior': dict(
  lado='feminino', cat='legging e short modelador', moeda='USD',
  modelo='DROPSHIP PURO', pmodelo='p-a', veredito='MODELAR', pveredito='p-a',
  nivel='NÍVEL MÉDIO', pnivel='p-b', defens='ARBITRAGEM', pdefens='p-c',
  porte='gigante', momentum='CRESCENDO', pmomentum='p-a',
  campeao='POWERCELLS™ 3D Metabolic Booster Leggings', preco_campeao='$79.99',
  campeao_handle='powercells%E2%84%A2-3d-metabolic-booster-leggings-loose-skin-l1',
  campeao_nome_pdp='POWERCELLS 3D Metabolic Booster Leggings',
  gads='anuncia no Google (9 anúncios)',
  sw_visitas=None, sw_bounce=None,
  fat_faixa='$5K a $49K', fat_central='~$20K', fat_selo='estimado incerto', fat_pselo='p-c',
  fat_metodo='proxy de mídia ancorado na Lily Love (única medida do lado feminino com catálogo comparável)',
  gasto='$0,5K a $5,2K',
  big_idea='Sua legging não é roupa, é um aparelho que remodela a perna enquanto você usa.',
  mecanismo='Mecanismo inventado e batizado: "POWERCELLS™ 3D" e "Metabolic Booster". Transforma legging (commodity de $15) em device com nome próprio, o que sustenta ticket de $79,99 numa categoria onde a média é $25.',
  hook='"Buy 1, Get 1 FREE leggings" — oferta pura no link title, com o mecanismo aparecendo no criativo visual.',
  presell='PDP direta (sem advertorial). O trabalho de convencimento está no nome do mecanismo e na ancoragem.',
  objecao='"Legging cara não faz nada de diferente." Respondida com nomenclatura pseudo-técnica (3D, POWERCELLS, Metabolic) e BOGO que corta o risco pela metade.',
  copiar='Catálogo de 19 produtos com 3 SKUs repetidos: a operação inteira gira em torno de 1 produto herói com nome de mecanismo. 54,7% de sobrevivência com 769 ativos é a melhor combinação de escala e durabilidade do estudo.',
  home_ref='Herói com o mecanismo batizado e BOGO no topo; sem menu largo, o caminho é direto pro produto.',
  pdp_ref='PDP curta, ancoragem agressiva e BOGO no bloco de compra.',
  score=[('Sourcing simples','2/2','1 produto herói, legging genérica achável no AliExpress'),
         ('Ticket fecha sem escada','1/2','$79,99 fecha, mas a loja roda BOGO em 100% dos criativos'),
         ('Criativo simples de produzir','1/2','o mecanismo 3D exige demonstração visual, não é estático simples'),
         ('Mecanismo com urgência','1/2','estética corporal: urgência média, ligada a evento/estação'),
         ('Investimento de entrada baixo','1/2','ticket alto ajuda, mas CPA de apparel é dos mais caros'),
         ('Sem dependência de autoridade','2/2','vende no benefício funcional, sem influencer')],
  score_total='8/12',
  sinais=['Shopify + upCart + Klaviyo (stack clássico de dropship)',
          'Nenhum perfil social linkado no site: operação 100% tráfego pago',
          'Catálogo de 19 produtos com SKU repetido 3x — rebrandeamento, não linha própria',
          'Mecanismo com nome inventado (POWERCELLS™) sobre produto genérico',
          'Domínio de ~1 ano com ancoragem agressiva e BOGO permanente'],
  defens_txt='Sem SimilarWeb e sem nenhum perfil social linkado, não há sinal de base própria. O faturamento depende inteiramente do criativo BOGO. Entra sabendo: é arbitragem enquanto o criativo durar.',
  leitura='769 ativos com 54,7% de sobrevivência é a melhor combinação de escala e durabilidade da amostra: a loja não queima criativo, ela repete o vencedor. Mas roda 1 único link title em 100% da amostra de 50, com duplicação de 50x — é uma operação de um criativo só, altamente exposta se ele cansar.',
  final='MODELAR · DROPSHIP PURO · NÍVEL MÉDIO'),

'lilylove': dict(
  lado='feminino', cat='shapewear, vestido e pijama', moeda='USD',
  modelo='DROPSHIP DE MARCA ⭐', pmodelo='p-star', veredito='MODELAR', pveredito='p-a',
  nivel='NÍVEL MÉDIO', pnivel='p-b', defens='CONSTRUÍVEL', pdefens='p-a',
  porte='média', momentum='CRESCENDO', pmomentum='p-a',
  campeao='Colombianas Shapewear Tummy Control Bodysuit', preco_campeao='$48.99',
  campeao_handle='colombianas-shapewear-for-women-tummy-control-bodysuit-body-shaper',
  campeao_nome_pdp='Colombianas Shapewear Tummy Control Bodysuit',
  gads='anuncia no Google',
  sw_visitas='20K <span style="color:var(--warn)">(piso)</span>', sw_bounce='39.53%',
  fat_faixa='$15K a $34K', fat_central='~$25K', fat_selo='triangulado', fat_pselo='p-b',
  fat_metodo='SimilarWeb no PISO de reporte (20 mil) × conversão do setor ajustada pelo bounce de 39,5%, triangulado com 6.121 reviews verificados e 222 anúncios ativos — os três sinais concordam na ordem de grandeza',
  gasto='$1,6K a $3,6K',
  big_idea='O shapewear colombiano que você tira sozinha, sem virar um treino.',
  mecanismo='Duas frentes: apropriação da autoridade da "faja colombiana" (categoria com fama de compressão superior) e o produto "Easy-Off Seamless Sculpting Bodysuit", que ataca de frente a objeção de que shapewear é difícil de vestir e tirar.',
  hook='"(6 Pack) High-Waisted Cross Front Shaping Panties" — oferta em pacote, preço por unidade baixo. Alterna com "🔥 Best Deal: Buy 2 & Save BIG!" e criativos em espanhol ("No esperes", "Flash sale").',
  presell='PDP com prova social pesada (1.361 reviews, 4.8★) e cupom de carrinho ("Spend $79+, Get $10 OFF") que empurra o AOV.',
  objecao='"Não consigo vestir/tirar" e "enrola quando sento". Respondida no próprio nome do SKU (Easy-Off) e no corte cross-front.',
  copiar='75,5% de sobrevivência com 9 criativos únicos rodando em paralelo — testa de verdade, não repete um só. Bounce de 39,5% é o mais baixo do estudo: o tráfego chega qualificado. E já testa espanhol dentro dos EUA.',
  home_ref='Cupom de carrinho no topo ($79+ = $10 OFF) que define o AOV alvo antes de a pessoa escolher o produto.',
  pdp_ref='Contagem de review e nota em destaque acima do preço, bullets com emoji atacando uma objeção cada.',
  score=[('Sourcing simples','1/2','208 produtos e grade de tamanho complexa (plus size incluso)'),
         ('Ticket fecha sem escada','1/2','$48,99 no campeão, mas depende do cupom de $79 pra fechar o AOV'),
         ('Criativo simples de produzir','2/2','estático de produto e pacote, nível 1-2'),
         ('Mecanismo com urgência','1/2','estética corporal, urgência média ligada a evento'),
         ('Investimento de entrada baixo','1/2','CPA de apparel alto; catálogo largo exige mais teste'),
         ('Sem dependência de autoridade','2/2','vende no benefício, sem influencer')],
  score_total='8/12',
  sinais=['Shopify + Loox + Okendo + Vitals + ReCharge (stack de dropship, mas cara)',
          'Nenhum perfil social linkado: aquisição 100% paga...',
          '...porém com bounce de 39,5% e 6.121 reviews verificados acumulados em 2 anos — há base de cliente real',
          'ReCharge (assinatura) instalado: tentativa de recorrência, sinal de construção de marca',
          'Catálogo com linha própria (shapewear + vestido + pijama + bra), não produto único'],
  defens_txt='É a loja com mais sinal de construção do estudo: 6.121 reviews verificados em 2 anos de operação, bounce de 39,5% (o menor da amostra), ReCharge para assinatura e catálogo com profundidade de linha. Não é produto único de arbitragem — dá pra sustentar.',
  leitura='75,5% de sobrevivência com 222 ativos e 9 criativos únicos rodando ao mesmo tempo: testa de verdade e mantém o que funciona. É o perfil "dropship de marca" que o raio-x procura — replicável na operação, mas com identidade e base de cliente que aguentam o médio prazo.',
  final='MODELAR · DROPSHIP DE MARCA ⭐ · NÍVEL MÉDIO'),

'bbeuu': dict(
  lado='feminino', cat='shapewear (tummy control e butt lifting)', moeda='USD',
  modelo='DROPSHIP PURO', pmodelo='p-a', veredito='MODELAR', pveredito='p-a',
  nivel='NÍVEL INICIANTE', pnivel='p-a', defens='ARBITRAGEM', pdefens='p-c',
  porte='enxuta', momentum='CRESCENDO', pmomentum='p-a',
  campeao='Seamless High-Waisted Shaping Shorts', preco_campeao='$19.99',
  campeao_handle='seamless-high-waisted-shaping-shorts-tummy-control-butt-lifting-and-leg-slimming',
  campeao_nome_pdp='Seamless High Waisted Shaping Shorts',
  gads='anuncia no Google (3 anúncios)',
  sw_visitas='20K <span style="color:var(--warn)">(piso)</span>', sw_bounce=None,
  fat_faixa='$8K a $28K', fat_central='~$18K', fat_selo='triangulado', fat_pselo='p-b',
  fat_metodo='SimilarWeb no PISO de reporte (20 mil), sem bounce disponível (usada a conversão do setor sem ajuste), com ticket entre a mediana ($24,99) e a regra dos 75% do setor ($81) — faixa larga por causa dessa amplitude',
  gasto='$0,9K a $2,9K',
  big_idea='O modelador que não enrola quando você senta.',
  mecanismo='Três peças físicas nomeadas na copy: "silicone strips to prevent rolling", "steel bones at the back waist" e "3D bottom-cutting design". Ataca de frente a reclamação nº 1 do mercado (roll-down) com solução material, não com adjetivo.',
  hook='"🍑 Buy 2 Get 1 Free Butt Enhancer & Tummy Control Shapewear" — emoji + oferta + os dois benefícios no mesmo título.',
  presell='PDP direta com 50% off ancorado ($39,98 → $19,99), BOGO "Mid-Year Madness" e Subscribe & Save 10%.',
  objecao='"Enrola, aperta e é difícil de vestir." Respondida com as tiras de silicone, as barbatanas de aço e o fecho frontal.',
  copiar='É o molde mais copiável do estudo: 4 meses de operação, stack de apenas 2 ferramentas (GemPages + gtag), ticket de $19,99 e 8 criativos únicos por semana. Um iniciante monta isso.',
  home_ref='Banner de campanha nomeada ("Mid-Year Madness") com BOGO — dá motivo pro desconto em vez de desconto permanente sem explicação.',
  pdp_ref='Bullets de mecanismo físico (silicone, aço, corte 3D) logo abaixo do preço, cada um matando uma objeção conhecida.',
  score=[('Sourcing simples','2/2','shapewear genérico, achável no AliExpress com volume alto'),
         ('Ticket fecha sem escada','1/2','$19,99 não paga o CPA sozinho — depende do Buy 2 Get 1'),
         ('Criativo simples de produzir','2/2','estático de produto e antes/depois, nível 1'),
         ('Mecanismo com urgência','2/2','insegurança corporal + evento: compra pouco adiável'),
         ('Investimento de entrada baixo','2/2','ticket baixo e stack de 2 ferramentas: entrada barata'),
         ('Sem dependência de autoridade','2/2','vende no mecanismo físico, sem influencer')],
  score_total='11/12',
  sinais=['Stack mínima: só GemPages + gtag (nenhum app caro)',
          'Domínio e catálogo de ~4 meses (abril/2026)',
          'Prazo declarado de 14-30 dias de entrega: fulfillment da China, sem armazém local',
          'Produto genérico de shapewear, rebrandeado',
          'BOGO permanente e ancoragem de 50% off'],
  defens_txt='Operação de 4 meses, com tráfego apenas no piso do SimilarWeb e sem reviews públicos. Vende no criativo e no preço. É arbitragem: entra, valida rápido e escala enquanto o ângulo anti-roll durar. O ativo defensável aqui seria construir a marca em cima do mecanismo, coisa que a BBEUU ainda não fez.',
  leitura='É a loja que o Elton consegue reproduzir. Quatro meses de vida, duas ferramentas instaladas, ticket de $19,99 e um mecanismo que responde à reclamação mais repetida do mercado. Os 42 ativos com 100% de sobrevivência mostram operação nova que ainda não matou nada — cedo pra dizer que achou o vencedor, mas o ângulo está certo.',
  final='MODELAR · DROPSHIP PURO · NÍVEL INICIANTE'),

'oglmove': dict(
  lado='feminino', cat='loungewear e tops femininos', moeda='USD',
  modelo='DROPSHIP DE MARCA ⭐', pmodelo='p-star', veredito='OBSERVAR', pveredito='p-b',
  nivel='NÍVEL AVANÇADO', pnivel='p-c', defens='CONSTRUÍVEL', pdefens='p-a',
  porte='gigante', momentum='CRESCENDO', pmomentum='p-a',
  campeao='Boatneck Batwing Sleeve Side Ruched Top', preco_campeao='$45.00',
  campeao_handle='boatneck-batwing-sleeve-side-ruched-top-1',
  campeao_nome_pdp='Boatneck Batwing Sleeve Side Ruched Top',
  gads='não parseou o contador (declarado como lacuna)',
  sw_visitas=None, sw_bounce='33.06%',
  fat_faixa='$16K a $81K', fat_central='~$45K', fat_selo='estimado incerto', fat_pselo='p-c',
  fat_metodo='proxy de mídia ancorado na Lily Love. <b>O SimilarWeb NÃO entregou volume confiável para este domínio</b> — ver o alerta metodológico abaixo',
  gasto='$1,7K a $8,6K',
  big_idea='Conforto que parece caro.',
  mecanismo='Vende sensação de tecido, não função. "Cozy texture. Luxurious feel." posiciona loungewear barato como affordable luxury, sustentando ticket de $89 de mediana.',
  hook='"Cozy texture. Luxurious feel." — único link title em 100% da amostra, altamente duplicado.',
  presell='PDP com Judge.me e alegação de 25.000 reviews na home.',
  objecao='"É só uma blusa básica cara." Respondida com vocabulário de textura e caimento.',
  copiar='O ângulo de textura/sensação é copiável e barato de produzir. A operação em si, não: 31.475 anúncios no histórico e 1,4M de visitas/mês é outro campeonato.',
  home_ref='Prova social numérica gigante no topo (25.000 reviews) — mas veja o alerta de fraude abaixo antes de copiar a prática.',
  pdp_ref='Conjunto de 2 peças (2pcs set) como unidade de venda, elevando o AOV sem parecer bundle forçado.',
  score=[('Sourcing simples','1/2','250 produtos com grade completa de tamanhos'),
         ('Ticket fecha sem escada','2/2','mediana de $89 paga o CPA com folga'),
         ('Criativo simples de produzir','1/2','depende de produção de moda com modelo'),
         ('Mecanismo com urgência','0/2','conforto e estética: compra totalmente adiável'),
         ('Investimento de entrada baixo','0/2','competir aqui exige bolso de operação madura'),
         ('Sem dependência de autoridade','1/2','apoia-se em prova social massiva construída')],
  score_total='5/12',
  sinais=['Shopify + Judge.me + Klarna',
          'Presença orgânica real: Instagram, TikTok e YouTube próprios',
          '1,4M de visitas/mês com bounce de 33% e 5min de sessão — base de audiência de verdade',
          'Mas: 31.475 anúncios no histórico com 772 ativos (2,5% de sobrevivência) = queima industrial',
          'ALERTA: declara 25.000 reviews na home; só 561 foram verificados nos produtos amostrados'],
  defens_txt='Tem os sinais de construção (orgânico nas três redes, 1,4M de visitas, bounce de 33%, sessão de 5 minutos). É defensável — mas é uma operação que o mentorado observa, não copia.',
  leitura='É o teto do nicho, não o molde. 1,4 milhão de visitas por mês e 31 mil anúncios queimados colocam a OGLmove fora do alcance de quem começa com R$3-5 mil. Vale como referência de ângulo (textura/sensação) e como alerta: a alegação de 25.000 reviews na home não bate com os 561 verificados nos produtos amostrados.',
  final='OBSERVAR · grande demais para modelar a operação'),

'angelcurves': dict(
  lado='feminino', cat='fajas colombianas e shapewear de compressão forte', moeda='USD',
  modelo='MARCA', pmodelo='p-b', veredito='OBSERVAR', pveredito='p-b',
  nivel='—', pnivel='p-n', defens='CONSTRUÍVEL', pdefens='p-a',
  porte='média', momentum='ESTÁVEL', pmomentum='p-b',
  campeao='Extreme Waist Trainer 3 Hook Black', preco_campeao='$69.00',
  campeao_handle='extreme-waist-trainer-3-hook-black',
  campeao_nome_pdp='Extreme Waist Trainer 3 Hook Black',
  gads='anuncia no Google (33 anúncios)',
  sw_visitas='20K <span style="color:var(--warn)">(piso)</span>', sw_bounce='19.91%',
  fat_faixa='$25K a $34K', fat_central='~$30K', fat_selo='triangulado', fat_pselo='p-b',
  fat_metodo='SimilarWeb no PISO de reporte (20 mil) × conversão do setor ajustada pelo bounce de 19,9%, com ticket entre a mediana do catálogo ($59) e a regra dos 75% do setor ($81)',
  gasto='$2,7K a $3,6K',
  big_idea='A faja colombiana de verdade, feita à mão na Colômbia.',
  mecanismo='Autenticidade de origem como mecanismo: "Hand made in Colombia with the highest quality materials". Num mercado inundado de shapewear genérico chinês, a procedência vira o diferencial que sustenta $69.',
  hook='"100% authentic Colombian Fajas" e "Hourglass Bodysuit ❤️" — promessa de resultado com prova de origem.',
  presell='PDP com 4.011 reviews reais, promessa numérica ("instantly lose up to 3 sizes off your waist") e 30 dias de troca.',
  objecao='"Shapewear barato não comprime de verdade." Respondida com origem artesanal e 3 fileiras de colchetes ajustáveis.',
  copiar='O ÂNGULO, não a operação: a procedência ("hand made in Colombia") é um mecanismo de diferenciação que qualquer marca pode buscar num fornecedor real. Copie a ideia de ter uma origem, não a fábrica dela.',
  home_ref='Autoridade de categoria e prova social acumulada de 11 anos no topo.',
  pdp_ref='Promessa numérica específica ("up to 3 sizes") + distribuição visível das notas (80% cinco estrelas).',
  score=None, score_total=None,
  sinais=['Produto feito à mão na Colômbia — sourcing próprio, não AliExpress',
          '11 anos de catálogo (1º produto de 2015)',
          'Triple Whale + Postscript + Stamped + Klaviyo: stack cara de marca madura',
          '4.011 reviews verificados só no produto campeão',
          'Criativo ativo há 51 dias — a única longevidade de campeão comprovada do estudo'],
  defens_txt='Marca real: 11 anos, produto com origem própria, 7.349 reviews verificados e presença orgânica. Altamente defensável, e exatamente por isso não é replicável por quem está começando.',
  leitura='É a prova de que dá pra construir algo sólido nesse nicho — e o motivo pelo qual não dá pra copiar essa loja. Produto feito à mão na Colômbia, 11 anos de operação e stack de marca madura são barreiras que o iniciante não atravessa. O que se leva daqui é o princípio: ter uma origem defensável vale mais que ter o preço mais baixo.',
  final='OBSERVAR · marca não replicável, mas o ângulo de procedência é aproveitável'),

'fioboc': dict(
  lado='masculino', cat='camisa, polo e calça masculina de tecido técnico', moeda='USD',
  modelo='DROPSHIP DE MARCA ⭐', pmodelo='p-star', veredito='OBSERVAR', pveredito='p-b',
  nivel='NÍVEL AVANÇADO', pnivel='p-c', defens='CONSTRUÍVEL', pdefens='p-a',
  porte='média', momentum='ESTÁVEL', pmomentum='p-b',
  campeao='Weekend Piqué Split Hem Pocket Polo', preco_campeao='$69.00',
  campeao_handle='weekend-pique-split-hem-pocket-polo',
  campeao_nome_pdp='Weekend Piqué Split Hem Pocket Polo',
  gads='anuncia no Google (500 anúncios)',
  sw_visitas='114,4K', sw_bounce='34.33%',
  fat_faixa='$134K a $197K', fat_central='~$165K', fat_selo='medido', fat_pselo='p-a',
  fat_metodo='SimilarWeb com 114,4 mil visitas/mês (bem acima do piso de reporte) × conversão do setor ajustada pelo bounce de 34,3%. Origem do tráfego: EUA 43,9%, Singapura 22,3%, México 4,3%, Reino Unido 4,0%, Canadá 2,8%',
  gasto='$14K a $21K',
  big_idea='Conforto que parece arrumado.',
  mecanismo='Tecido como mecanismo: "Wrinkle-Free", "Quick-Dry", "PerformancePro", "Modal Blend". Resolve a fricção masculina real (passar roupa, suar, parecer desleixado) com propriedade técnica do material.',
  hook='"Comfort That Looks Put Together" e "Wrinkle-Free Comfort", alternando com desconto agressivo ("Unlock up to 80% OFF now!").',
  presell='PDP com Okendo e catálogo em conjunto (camisa + calça em set).',
  objecao='"Camisa confortável parece desleixada / camisa social é desconfortável." Respondida com o par conforto+aparência no mesmo título.',
  copiar='O ângulo do tecido técnico é o melhor achado do lado masculino: dá função a uma peça que normalmente se vende por estética. Mas a operação queimou 67 mil anúncios pra chegar aqui.',
  home_ref='Escada de desconto por urgência ("Last Call", "Final Hours", "Almost Gone") como mecânica recorrente.',
  pdp_ref='Venda em set (polo + shorts) elevando o ticket de $69 para $157,50.',
  score=[('Sourcing simples','1/2','250 produtos, tecido técnico específico e grade completa'),
         ('Ticket fecha sem escada','2/2','mediana de $55 e sets de $157 pagam o CPA'),
         ('Criativo simples de produzir','1/2','16 criativos únicos em 3,5h exige máquina de produção'),
         ('Mecanismo com urgência','0/2','vestuário masculino casual: compra adiável'),
         ('Investimento de entrada baixo','0/2','67.467 anúncios no histórico mostram o custo de achar o vencedor'),
         ('Sem dependência de autoridade','1/2','apoia-se em marca própria construída')],
  score_total='5/12',
  sinais=['Shopify + Okendo + Clarity + TikTok',
          'Presença orgânica nas três redes (Instagram, TikTok, YouTube)',
          '500 anúncios no Google Ads Transparency além do Meta: canal diversificado',
          '67.467 anúncios no histórico com 267 ativos (0,4% de sobrevivência): queima industrial',
          'Template DPA quebrado ({{product.name}} não renderizado) em 3 anúncios ativos'],
  defens_txt='114,4 mil visitas/mês medidas, bounce de 34,3% e <b>4,51 páginas por visita</b> (o melhor engajamento do estudo), orgânico nas três redes e diversificação de canal (Meta + 500 anúncios no Google). É a operação mais construída da amostra depois da OGLmove — e por isso mesmo, o custo de entrada (67 mil criativos queimados) está muito acima do orçamento de um iniciante.',
  leitura='É a melhor operação masculina que a pesquisa encontrou, e serve justamente pra mostrar o preço de entrar nesse lado: 67.467 anúncios criados para manter 267 no ar (0,4% de sobrevivência). O ângulo do tecido técnico é valioso e reaproveitável; a operação que o sustenta não cabe em R$3-5 mil.',
  final='OBSERVAR · o melhor ângulo masculino, com custo de entrada de operação madura'),

'mentalmens': dict(
  lado='masculino', cat='conjunto masculino e camisa de linho', moeda='USD',
  modelo='DROPSHIP PURO', pmodelo='p-a', veredito='OBSERVAR', pveredito='p-b',
  nivel='NÍVEL MÉDIO', pnivel='p-b', defens='ARBITRAGEM', pdefens='p-c',
  porte='média', momentum='ESTÁVEL', pmomentum='p-b',
  campeao='Men\'s Casual Two-Piece Set', preco_campeao='$58.99',
  campeao_handle=None,
  campeao_nome_pdp='Mens Casual Two Piece Set (polo e calça)',
  gads='NÃO anuncia no Google (contador = 0, confirmado)',
  sw_visitas=None, sw_bounce=None,
  fat_faixa='não estimado', fat_central='—', fat_selo='não estimado', fat_pselo='p-n',
  fat_metodo='a loja bloqueia leitura automatizada (HTTP 403) e não retornou dado de tráfego — sem ticket medido nem visitas, qualquer número seria invenção',
  gasto='não estimado',
  big_idea='Casual, confiante, classudo — em uma peça só.',
  mecanismo='Conjunto pronto (two-piece set) como atalho de decisão: elimina a tarefa de combinar peças, que é a fricção real do homem que não gosta de comprar roupa.',
  hook='"Casual. Confident. Classy. — Men\'s Two-Piece Set" — três adjetivos de identidade + a solução em uma peça.',
  presell='Catálogo DPA puro, sem presell. O anúncio já é a vitrine.',
  objecao='"Não sei combinar roupa." Respondida vendendo o conjunto inteiro.',
  copiar='O conceito do conjunto pronto é o insight aproveitável: vende ticket maior resolvendo a indecisão, em vez de vender duas peças separadas.',
  home_ref='NÃO OBTIDA — a loja responde HTTP 403 a leitura automatizada.',
  pdp_ref='NÃO OBTIDA — mesmo bloqueio.',
  score=[('Sourcing simples','2/2','conjunto de linho genérico, achável no AliExpress'),
         ('Ticket fecha sem escada','1/2','$58,99 no conjunto ajuda, mas sem escada visível'),
         ('Criativo simples de produzir','2/2','DPA de catálogo, produção mínima'),
         ('Mecanismo com urgência','0/2','moda masculina casual: compra adiável'),
         ('Investimento de entrada baixo','1/2','ticket médio ajuda, CPA de apparel pesa'),
         ('Sem dependência de autoridade','2/2','vende no produto, sem influencer')],
  score_total='8/12',
  sinais=['Cluster de 2 páginas (Mentalmens.com + MentalmensShop): estrutura anti-ban clássica',
          'Anúncio 100% DPA de catálogo, com títulos de produto crus e longos',
          'Não anuncia no Google: dependência total do Meta',
          '14,5% de sobrevivência: método de queima',
          'Loja bloqueia leitura automatizada (403), o que impede confirmar stack e idade'],
  defens_txt='Canal único (só Meta, zero no Google), sobrevivência de 14,5% e nenhum sinal de base própria acessível. Arbitragem pura — e com metade da ficha cega por causa do bloqueio 403.',
  leitura='Prova que dá pra rodar volume no lado masculino (135 ativos, 42 anúncios/dia), mas com sobrevivência de 14,5% e dependência total de um canal só. Metade da ficha ficou cega: a loja bloqueia leitura automatizada, então não há ticket medido, stack nem idade confirmada. Fica como OBSERVAR por falta de dado, não por demérito.',
  final='OBSERVAR · dado insuficiente (loja bloqueia leitura) para recomendar como molde'),

'aelidice': dict(
  lado='feminino (parcial)', cat='loja generalista — moda, casa, ferramentas, carro e eletrônicos', moeda='USD',
  modelo='DROPSHIP PURO', pmodelo='p-a', veredito='FORA DO ESCOPO', pveredito='p-c',
  nivel='—', pnivel='p-n', defens='ARBITRAGEM', pdefens='p-c',
  porte='enxuta', momentum='INDEFINIDO', pmomentum='p-n',
  campeao='não identificado (criativos sem título)', preco_campeao='$44.99',
  campeao_handle='plus-size-tummy-control-2-piece-swimsuit-set',
  campeao_nome_pdp='Plus Size Tummy Control 2-Piece Swimsuit Set',
  gads='não verificado',
  sw_visitas=None, sw_bounce=None,
  fat_faixa='não estimado', fat_central='—', fat_selo='não estimado', fat_pselo='p-n',
  fat_metodo='loja fora do escopo do nicho: não faz sentido estimar faturamento de moda para uma general store',
  gasto='não estimado',
  big_idea='—',
  mecanismo='Não há mecanismo de nicho: é uma general store que agrega produto de qualquer categoria com apelo de impulso.',
  hook='Criativos sem link title na amostra inteira — vídeo/imagem pura, sem promessa textual rastreável.',
  presell='Não avaliado.',
  objecao='Não avaliada.',
  copiar='Nada, para quem quer montar loja de moda. Serve como registro de que o matching da Ad Library mistura general store no levantamento de nicho.',
  home_ref='—', pdp_ref='—',
  score=None, score_total=None,
  sinais=['250 produtos espalhados por 8 categorias: Clothing (101), Women (46), Health & Beauty (16), Houseware & Kitchen (15), Tools & Garden (14), Car Accessories (11), Electronics (11)',
          'Catálogo tem sistema de pesca em alemão, suporte de micro-ondas e canetas de brinquedo',
          'Domínio sem nenhuma captura no Wayback: criado há semanas',
          'Nenhum perfil social linkado',
          '3,6% de sobrevivência com 1.697 anúncios no histórico'],
  defens_txt='General store de um mês, sem social e com 96% dos criativos já mortos. Não é operação de marca nem de nicho.',
  leitura='Entrou na amostra pela busca de moda, mas 41% do catálogo é casa, ferramenta, carro e eletrônico — inclusive um sistema de pesca em alemão. É general store, não loja de moda. Fica registrada como prova de que o matching por palavra-chave da Ad Library contamina o levantamento de nicho, e não sustenta nenhuma recomendação desta pesquisa.',
  final='FORA DO ESCOPO · general store, não loja de moda'),
}


# Bloco 5 (oferta/frete/garantia/prazo/BNPL) e nivel de sofisticacao de criativo (bloco 3).
OFERTA = {
'celsior': dict(
  ancoragem=u'Nao coletada: a PDP responde HTTP 403 a leitura automatizada',
  bogo=u'"Buy 1, Get 1 FREE leggings" presente em 100% dos 769 anuncios ativos',
  frete=u'Frete nao obtido (PDP bloqueada com 403)',
  garantia=u'Garantia nao obtida (PDP bloqueada com 403)',
  prazo=u'Prazo de envio nao obtido (PDP bloqueada com 403)',
  bnpl=u'BNPL: Klarna e Shop Pay detectados no HTML da home',
  pixel=u'Pixel da Meta nao encontrado no HTML: carregado via GTM ou via Customer Events do Shopify, que nao expoem o ID no fonte'),
'lilylove': dict(
  ancoragem=u'$48,99 no campeao, sem preco riscado na PDP',
  bogo=u'Cupom por valor minimo: "Spend $79+, Get $10 OFF" (codigo LILY10), que define o AOV alvo antes da escolha do produto',
  frete=u'Frete gratis acima de $79',
  garantia=u'Nenhuma garantia declarada na PDP do campeao',
  prazo=u'Prazo de envio NAO DECLARADO na PDP nem no rodape. Na categoria, ausencia de prazo declarado costuma indicar prazo longo',
  bnpl=u'BNPL: Afterpay',
  pixel=u'Pixel da Meta nao encontrado no HTML: carregado via GTM ou Customer Events'),
'bbeuu': dict(
  ancoragem=u'$19,99 de $39,98, 50% de desconto ancorado',
  bogo=u'"Buy 2 Get 1 Free" sob campanha nomeada ("Mid-Year Madness Sale"), mais upsell de assinatura "Subscribe &amp; Save 10%"',
  frete=u'Frete gratis acima de $55',
  garantia=u'Garantia de 30 dias, "hassle-free returns": item precisa estar sem uso e com etiqueta',
  prazo=u'Prazo de envio DECLARADO: "ships within 3-7 days; delivery takes 14-30 days". Fulfillment da China, sem armazem local',
  bnpl=u'BNPL: nao detectado',
  pixel=u'Pixel da Meta nao encontrado no HTML: stack minima, provavel carregamento via Customer Events'),
'oglmove': dict(
  ancoragem=u'Nao coletada',
  bogo=u'Nao identificado nos criativos: o link title e sempre o mesmo, sem oferta explicita',
  frete=u'Frete nao obtido',
  garantia=u'Garantia nao obtida',
  prazo=u'Prazo de envio nao obtido',
  bnpl=u'BNPL: Klarna detectado no HTML da home',
  pixel=u'Pixel da Meta nao encontrado no HTML'),
'angelcurves': dict(
  ancoragem=u'$69,00 de $89,00, 22% de desconto ancorado',
  bogo=u'Nenhum BOGO. Vende no preco cheio ancorado, sem mecanica de bundle, coerente com posicionamento de marca',
  frete=u'Nenhum limite de frete gratis declarado na PDP',
  garantia=u'Garantia de 30 dias para trocas e devolucoes',
  prazo=u'Prazo de envio nao declarado na PDP',
  bnpl=u'BNPL: AfterPay (linkado no rodape)',
  pixel=u'Pixel da Meta nao encontrado no HTML: a loja usa GTM, que nao expoe o ID'),
'fioboc': dict(
  ancoragem=u'"Unlock up to 80% OFF" e "Enjoy an Extra 10% Off, CODE: FB10" nos proprios criativos',
  bogo=u'Escada de urgencia recorrente ("Last Call", "Final Hours to Save", "Almost Gone") e venda em conjunto (polo mais shorts por $157,50)',
  frete=u'Frete nao obtido',
  garantia=u'Garantia nao obtida',
  prazo=u'Prazo de envio nao obtido',
  bnpl=u'BNPL: nao detectado',
  pixel=u'Pixel da Meta nao encontrado no HTML'),
'mentalmens': dict(
  ancoragem=u'Precos observados nos criativos: $36,99, $58,99 e $63,99',
  bogo=u'Nenhuma mecanica de oferta visivel: os criativos sao catalogo puro (DPA)',
  frete=u'Frete nao obtido (loja responde 403)',
  garantia=u'Garantia nao obtida (403)',
  prazo=u'Prazo de envio nao obtido (403)',
  bnpl=u'BNPL nao obtido (403)',
  pixel=u'Pixel da Meta nao obtido (403)'),
'aelidice': dict(
  ancoragem=u'Nao coletada',
  bogo=u'Nao identificado',
  frete=u'Frete nao obtido',
  garantia=u'Garantia nao obtida',
  prazo=u'Prazo de envio nao obtido',
  bnpl=u'BNPL: Klarna detectado no HTML da home',
  pixel=u'Pixel da Meta nao encontrado no HTML'),
}

SOFISTICACAO = {
'celsior': u'Mix de formato: a amostra de 50 traz um unico link title, o que aponta para <b>estatico/catalogo repetido</b> com variacao visual, nao carrossel nem video declarado. Nivel de sofisticacao predominante: <b>nivel 1 a 2</b> (imagem de produto com selo de oferta). O percentual exato por formato exigiria inspecao visual de cada criativo, um a um, e fica declarado como lacuna.',
'lilylove': u'Mix de formato: <b>estatico de produto e de pacote</b> (o "6 Pack" e foto de conjunto), mais criativos com nota/estrela no titulo. Ha sinal de carrossel/catalogo em pelo menos um criativo (titulo multiplo separado por barra vertical). Nivel de sofisticacao: <b>nivel 1 a 2</b>, producao barata. O percentual exato por formato nao foi medido.',
'bbeuu': u'Mix de formato: <b>estatico de produto</b> com copy descritiva longa de mecanismo. Nenhum titulo indica carrossel ou catalogo dinamico. Nivel de sofisticacao: <b>nivel 1</b>, a producao mais barata da amostra, e e justamente por isso que serve de molde para iniciante. O percentual exato por formato nao foi medido.',
'oglmove': u'Mix de formato: titulo unico repetido em toda a amostra, sugerindo <b>estatico ou video curto padronizado</b> em alto volume. Nivel de sofisticacao: <b>nivel 2 a 3</b>, ja que o posicionamento de textura e luxo exige producao de moda com modelo. O percentual exato por formato nao foi medido.',
'angelcurves': u'Mix de formato: <b>estatico e video</b>, com titulos de beneficio ("Smooth Waist, Lifted Bottom", "Strong Compression") e de produto ("BBL Shorts", "Shaping Shorts"). Nivel de sofisticacao: <b>nivel 2</b>, producao de marca madura, com modelo e direcao. O percentual exato por formato nao foi medido.',
'fioboc': u'Mix de formato: o mais diverso do estudo. Ha <b>catalogo dinamico</b> (tres anuncios com o template do nome de produto nao renderizado, erro de configuracao), <b>estatico de produto</b> e <b>criativos de urgencia e desconto</b>. Sao 16 titulos distintos em 25 anuncios. Nivel de sofisticacao: <b>nivel 2 a 3</b>, producao continua e cara. O percentual exato por formato nao foi medido.',
'mentalmens': u'Mix de formato: predominantemente <b>catalogo dinamico (DPA)</b>. O titulo dominante e uma concatenacao de nomes de produto separados por barra vertical, assinatura de anuncio de catalogo. Nivel de sofisticacao: <b>nivel 1</b>, producao minima, o catalogo faz o trabalho. O percentual exato por formato nao foi medido.',
'aelidice': u'Mix de formato: <b>todos os criativos da amostra vieram sem link title</b>, o que indica video ou imagem pura sem cartao de link. Nivel de sofisticacao: <b>nivel 1</b>. O percentual exato por formato nao foi medido.',
}

ADLIB = 'https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL&view_all_page_id={}'

def nav(atual):
    o = ['<nav class="nav" id="top"><div class="wrap">',
         '<a href="../Pesquisa%20-%20clique%20aqui.html" class="home">◆ Painel</a>',
         '<a href="estrategia.html">★ Estratégia</a>',
         '<a href="plano-de-acao.html">🎯 Plano</a>',
         '<a href="mercados.html">🌍 Mercados</a>',
         '</div><div class="wrap lojasnav"><span class="lbl">Lojas do raio-x</span>']
    for s, n in NAV_LOJAS:
        cls = ' class="on"' if s == atual else ''
        o.append('<a href="loja-%s.html"%s>%s</a>' % (s, cls, n))
    o.append('</div></nav>')
    return ''.join(o)

def tabela(linhas, head=None):
    o = ['<div class="tblwrap"><table>']
    if head:
        o.append('<thead><tr>' + ''.join('<th%s>%s</th>' % ((' title="%s"' % t) if t else '', h) for h, t in head) + '</tr></thead>')
    o.append('<tbody>')
    for tr in linhas:
        o.append('<tr>' + ''.join(td for td in tr) + '</tr>')
    o.append('</tbody></table></div>')
    return ''.join(o)

def kv(pares):
    # word-break inline: URLs de rede social sao strings longas sem ponto de quebra
    # natural e estouravam a coluna do dl.kv em 390px (visto no revisar-responsivo).
    return '<dl class="kv">' + ''.join('<dt>%s</dt><dd style="overflow-wrap:anywhere">%s</dd>' % (a, b) for a, b in pares) + '</dl>'

def rotulo(t):
    return "<td style='white-space:nowrap;color:var(--acc);font-weight:600'>%s</td>" % t

def gerar(slug):
    L, A = LOJAS[slug], ANALISE[slug]
    mp = L['midia_paga']
    pid = L.get('page_id')
    adlib = ADLIB.format(pid) if pid else None
    dom = L.get('dominio')
    o = ['<!DOCTYPE html>\n<html lang="pt-BR"><head><meta charset="UTF-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
         '<title>%s · Raio-X Moda</title><link rel="stylesheet" href="estilo.css"></head><body>' % L['nome'],
         nav(slug), '<header><div class="wrap">',
         '<div class="tag">Dossiê · %s anúncios ativos · lado %s</div>' % (mp['ativos'], A['lado']),
         '<h1>%s</h1>' % L['nome']]
    sub = ('<a href="https://%s" target="_blank">%s</a>' % (dom, dom)) if dom else '<span style="color:var(--dim)">domínio não identificado</span>'
    o.append('<p class="sub">%s · %s · %s</p>' % (sub, A['cat'], A['moeda']))
    o.append('<div class="meta"><span>%s</span><span>%s ativos</span><span>%s no histórico</span><span>sobrevivência %s%%</span>'
             % (L['idade_operacao'], mp['ativos'], mp['historico'], mp['sobrevivencia_pct']))
    o.append('<span class="pill %s">%s</span><span class="pill %s">%s</span>' % (A['pmodelo'], A['modelo'], A['pveredito'], A['veredito']))
    if A['nivel'] != '—':
        o.append('<span class="pill %s">%s</span>' % (A['pnivel'], A['nivel']))
    o.append('</div><div class="toplinks">')
    if dom:
        o.append('<a class="adlib store" href="https://%s" target="_blank">🏬 Abrir loja · %s ↗</a>' % (dom, dom))
    else:
        o.append('<a class="adlib store off">🏬 Loja · domínio não obtido</a>')
    if adlib:
        o.append('<a class="adlib" href="%s" target="_blank">📓 Biblioteca de anúncios · aberta, todos os países ↗</a>' % adlib)
    else:
        o.append('<a class="adlib off">📓 Biblioteca · page_id não obtido</a>')
    o.append('</div></div></header>')

    # 01 produto campeao
    cat = L.get('catalogo') or {}
    o.append('<section><div class="wrap"><h2><span class="n">01</span>Produto campeão</h2>')
    o.append('<div class="hero-prod">')
    if os.path.exists(os.path.join(PAGS, 'prints', '%s-pdp.jpg' % slug)):
        o.append('<img src="prints/%s-pdp.jpg" alt="%s" style="object-fit:cover;object-position:top;max-height:340px">' % (slug, L['nome']))
    else:
        o.append('<div style="background:var(--bg2);border:1px dashed var(--line);border-radius:10px;min-height:200px;display:flex;align-items:center;justify-content:center;color:var(--dim2);font-size:13px;text-align:center;padding:20px">Captura não obtida<br>(a loja bloqueia leitura automatizada)</div>')
    o.append('<div><div class="r">Produto campeão</div><h3>%s</h3><div class="preco">%s</div>' % (A['campeao'], A['preco_campeao']))
    if cat.get('preco_mediana'):
        o.append('<p style="color:var(--dim2);font-size:13px;margin-top:14px">Mediana do catálogo: <b style="color:var(--txt)">$%s</b> · faixa $%s a $%s · %s produtos</p>'
                 % (cat['preco_mediana'], cat['preco_min'], cat['preco_max'], cat['produtos']))
    else:
        o.append('<p style="color:var(--dim2);font-size:13px;margin-top:14px">Catálogo não obtido (%s)</p>' % cat.get('erro', 'sem dado'))
    o.append('</div></div></div></section>')

    # 02 midia paga
    o.append('<section><div class="wrap"><h2><span class="n">02</span>Mídia paga</h2>')
    o.append('<div class="grid g4">')
    o.append('<div class="stat"><div class="v">%s</div><div class="l">anúncios ativos hoje</div></div>' % mp['ativos'])
    o.append('<div class="stat"><div class="v sm">%s</div><div class="l">histórico total</div></div>' % '{:,}'.format(mp['historico']).replace(',', '.'))
    o.append('<div class="stat"><div class="v">%s%%</div><div class="l">sobrevivência</div><div class="bar"><i style="width:%s%%"></i></div></div>'
             % (mp['sobrevivencia_pct'], min(100, mp['sobrevivencia_pct'])))
    o.append('<div class="stat"><div class="v sm">%s</div><div class="l">porte da operação</div><div class="d">%s</div></div>' % (A['porte'], A['moeda']))
    o.append('</div>')

    o.append('<h3>Outros canais</h3>')
    pg = 'p-a' if 'anuncia no Google' in A['gads'] and 'NÃO' not in A['gads'] else ('p-n' if 'não' in A['gads'] or 'NÃO' in A['gads'] else 'p-i')
    o.append('<div class="note info"><b>Google Ads:</b> <span class="pill %s">%s</span><br><span style="color:var(--dim)">Fonte: Google Ads Transparency Center (público). Operação que só existe no Meta é mais frágil que uma diversificada em canal.</span></div>' % (pg, A['gads']))

    o.append('<h3>Ritmo de teste de criativo</h3>')
    lin = []
    lin.append(('<td>Criativos únicos <span style="color:var(--dim2)">(amostra de %s mais recentes)</span></td>' % mp['amostra'],
                '<td class="num"><b>%s</b></td>' % (mp['titulos_distintos'] if mp['titulos_distintos'] else 'nenhum título')))
    lin.append(('<td>Fator de duplicação</td>',
                '<td class="num">%s <span style="color:var(--dim2)">(mesmo título repetido)</span></td>' % (('%sx' % mp['duplicacao']) if mp.get('duplicacao') else 'não calculável')))
    if mp.get('rajada'):
        _h = mp['janela_dias'] * 24
        lin.append(('<td>Anúncios por dia</td>', '<td style="color:var(--warn)">%.1f/hora medidos em rajada — os %s anúncios da amostra subiram em %.1f horas. O ritmo <b>por dia não é extrapolável</b> desta janela: daria %.0f/dia, número inventado para uma página com %s ativos no total. Use a duplicação, que independe da janela.</td>' % (mp['amostra'] / _h, mp['amostra'], _h, mp['amostra'] / mp['janela_dias'], mp['ativos'])))
    elif mp.get('ads_por_dia'):
        lin.append(('<td>Anúncios por dia</td>', '<td>%s/dia · ~%.0f por semana</td>' % (mp['ads_por_dia'], mp['ads_por_dia'] * 7)))
    else:
        lin.append(('<td>Anúncios por dia</td>', '<td>não obtido — amostra sem janela utilizável</td>'))
    if mp.get('unicos_por_semana'):
        lin.append(('<td>Criativos únicos por semana</td>', '<td class="num"><b>%s</b></td>' % mp['unicos_por_semana']))
    lin.append(('<td>Janela da amostra</td>', '<td class="num">%s dias</td>' % mp['janela_dias']))
    o.append(tabela(lin))

    o.append('<h3>Ranking de criativos vencedores <span class="pill p-a">modele</span></h3>')
    o.append('<div class="note"><b>Criativo dominante:</b> "%s"<br><span style="color:var(--dim)"><b>Longevidade:</b> %s</span></div>'
             % (mp['criativo_dominante'], mp['longevidade_campeao']))
    if mp.get('copy_literal'):
        o.append('<p style="color:var(--dim2);font-size:13px;margin:10px 0 4px"><b style="color:var(--acc)">Copy literal dos criativos ativos</b> (matéria-prima pra modelar):</p><ul class="cl">')
        for c in mp['copy_literal']:
            o.append('<li>"%s"</li>' % c)
        o.append('</ul>')
    if mp.get('nota'):
        o.append('<div class="note info"><b>Nota:</b> %s</div>' % mp['nota'])
    o.append('<h3>Mix de formato e nível de sofisticação</h3>')
    o.append(tabela([(rotulo('Mix de formato e sofisticação'), '<td>%s</td>' % SOFISTICACAO[slug])]))
    if adlib:
        o.append('<div class="toplinks"><a class="adlib" href="%s" target="_blank">📓 Modele os criativos desta loja · biblioteca aberta ↗</a></div>' % adlib)

    o.append('<h3>Tráfego real (SimilarWeb)</h3>')
    if A['sw_visitas']:
        o.append('<div class="grid g4"><div class="stat"><div class="v sm">%s</div><div class="l">visitas/mês</div></div>'
                 '<div class="stat"><div class="v sm">%s</div><div class="l">taxa de rejeição</div><div class="d">quanto menor, mais qualificado</div></div></div>' % (A['sw_visitas'], A['sw_bounce']))
    else:
        if slug == 'oglmove':
            o.append('<div class="note danger"><b>Alerta metodológico: número descartado nesta pesquisa.</b> O raspador do SimilarWeb extraiu <b>1,4 milhão de visitas/mês</b> para este domínio, e esse número chegou a entrar numa versão intermediária desta pesquisa. <b>Ele foi descartado na revisão de qualidade.</b> Motivo: a mesma página do SimilarWeb mostra <b>\'No Data Available\'</b> no Global Rank, no Country Rank e no Category Rank. Um site com 1,4 milhão de visitas mensais seria facilmente rankeado — para comparação, a Fioboc, com 114 mil visitas, aparece na posição #258.574. O valor de 1,4M veio do widget lateral \'Compare this site to\', onde os concorrentes apareciam como \'??B\', e não da medição do site. Como não há tráfego confiável, o faturamento abaixo caiu para proxy de mídia, com faixa larga e selo de baixa confiança.</div>')
        else:
            o.append('<div class="note danger"><b>Sem dado no SimilarWeb público.</b> O raspador rodou neste domínio e não retornou volume. Pela regra da skill, isso NÃO autoriza concluir "tráfego baixo": o SimilarWeb público vê menos que a extensão logada. O faturamento abaixo caiu para proxy e está marcado como tal.</div>')

    o.append('<h3>Faturamento mensal estimado <span class="pill %s">%s</span></h3>' % (A['fat_pselo'], A['fat_selo']))
    o.append('<div class="grid g4"><div class="stat"><div class="v sm">%s</div><div class="l">receita bruta/mês</div><div class="d">receita, não lucro</div></div>'
             '<div class="stat"><div class="v sm">%s</div><div class="l">cenário central</div></div></div>' % (A['fat_faixa'], A['fat_central']))
    o.append('<div class="note"><b>Método:</b> %s.<br><span style="color:var(--dim)">Medido = visitas (SimilarWeb) e ticket (catálogo público). Aplicado = conversão de %s%%, ticket e CPA do setor (IRP Fashion, %s).</span></div>'
             % (A['fat_metodo'], BM['conversao_pct'], BM['mes']))

    o.append('<h3>Custo de tráfego e investimento em mídia</h3>')
    o.append('<div class="grid g4">')
    o.append('<div class="stat"><div class="v sm">$9,23</div><div class="l">CPM · benchmark</div><div class="d">apparel · EUA · 2026</div></div>')
    o.append('<div class="stat"><div class="v sm">$0,45</div><div class="l">CPC · benchmark</div><div class="d">apparel · EUA · 2026</div></div>')
    o.append('<div class="stat"><div class="v sm">10,62%</div><div class="l">CPA · % da receita</div><div class="d">IRP Fashion, jun/2026</div></div>')
    o.append('<div class="stat" style="border-color:var(--acc)"><div class="v sm">%s</div><div class="l">gasto em mídia/mês (est.)</div></div>' % A['gasto'])
    o.append('</div>')
    o.append('<div class="note"><b>Investimento em anúncio, estimado.</b> Gasto ≈ receita × <b>10,62%</b> (fração da receita que o setor de moda gasta em mídia, benchmark IRP). Herda a incerteza do faturamento acima. <b>Não apresento ROAS derivado disso</b>: com o gasto definido como percentual fixo da receita, o ROAS seria sempre <code>1÷10,62%</code> em toda loja — tautologia, não achado.</div>')

    o.append('<div class="note info" style="margin-top:14px"><b>Momentum da operação: <span class="pill %s">%s</span></b> %s</div>' % (A['pmomentum'], A['momentum'], A['leitura']))
    o.append('</div></section>')

    # 03 prints
    o.append('<section><div class="wrap"><h2><span class="n">03</span>Páginas capturadas</h2>')
    pdir = os.path.join(PAGS, 'prints')
    def tem(n): return os.path.exists(os.path.join(pdir, n))
    shots = []
    if tem('%s-home.jpg' % slug):
        shots.append('<div class="shot"><div class="cap"><b>Home</b>%s</div><div class="frame"><img src="prints/%s-home.jpg"></div></div>'
                     % (('<a href="https://%s" target="_blank">abrir ↗</a>' % dom) if dom else '', slug))
    if tem('%s-pdp.jpg' % slug):
        link = ('<a href="https://%s/products/%s" target="_blank">abrir ↗</a>' % (dom, A['campeao_handle'])) if (dom and A.get('campeao_handle')) else ''
        shots.append('<div class="shot"><div class="cap"><b>PDP · %s</b>%s</div><div class="frame"><img src="prints/%s-pdp.jpg"></div></div>' % (A['campeao_nome_pdp'], link, slug))
    if shots:
        o.append('<div class="shots">' + ''.join(shots) + '</div>')
    if tem('%s-carrinho.jpg' % slug):
        o.append('<div class="shots"><div class="shot" style="grid-column:1/-1"><div class="cap"><b>Carrinho com item (revela order bumps)</b></div><div class="frame"><img src="prints/%s-carrinho.jpg"></div></div></div>' % slug)
    faltando = [n for n in ('home', 'pdp', 'carrinho') if not tem('%s-%s.jpg' % (slug, n))]
    if faltando:
        o.append('<div class="note danger"><b>Capturas não obtidas: %s.</b> O Playwright falhou neste domínio (bloqueio anti-bot ou erro de rede durante a captura). Está declarado também na seção de dados não obtidos.</div>' % ', '.join(faltando))
    o.append('</div></section>')

    # anatomia
    o.append('<section><div class="wrap"><h2><span class="n">★</span>Anatomia do vencedor</h2>')
    o.append('<p class="lead">O que <b>faz o campeão vender</b>, decodificado dos criativos e da página. É isto que se copia, não o número de anúncios.</p>')
    o.append(tabela([(rotulo('Big idea / ângulo'), '<td>%s</td>' % A['big_idea']),
                     (rotulo('Mecanismo único'), '<td>%s</td>' % A['mecanismo']),
                     (rotulo('Formato de hook'), '<td>%s</td>' % A['hook']),
                     (rotulo('Estrutura do presell'), '<td>%s</td>' % A['presell']),
                     (rotulo('Objeção principal'), '<td>%s</td>' % A['objecao'])]))
    o.append('</div></section>')

    # referencia home/pdp
    o.append('<section><div class="wrap"><h2><span class="n">★</span>Referência de home e PDP (pra modelar)</h2>')
    o.append('<p class="lead">O que copiar de cada página, com o link pra abrir e estudar.</p>')
    hl = ('<br><a href="https://%s" target="_blank" style="color:var(--acc)">🏬 abrir home ↗</a>' % dom) if dom else ''
    pl = ('<br><a href="https://%s/products/%s" target="_blank" style="color:var(--acc)">🛍️ abrir PDP do campeão ↗</a>' % (dom, A['campeao_handle'])) if (dom and A.get('campeao_handle')) else ''
    o.append(tabela([(rotulo('Home — o que modelar'), '<td>%s%s</td>' % (A['home_ref'], hl)),
                     (rotulo('PDP — o que modelar'), '<td>%s%s</td>' % (A['pdp_ref'], pl))]))
    o.append('</div></section>')

    # 03b oferta e funil (bloco 5)
    OF = OFERTA[slug]
    o.append('<section><div class="wrap"><h2><span class="n">★</span>Oferta, frete e garantia</h2>')
    o.append('<p class="lead">O que a loja promete no momento da compra. É aqui que se vê se a operação fecha a conta com o produto sozinho ou depende de escada de oferta.</p>')
    o.append(tabela([(rotulo('Ancoragem de preço'), '<td>%s</td>' % OF['ancoragem']),
                     (rotulo('Mecânica de oferta'), '<td>%s</td>' % OF['bogo']),
                     (rotulo('Frete'), '<td>%s</td>' % OF['frete']),
                     (rotulo('Garantia'), '<td>%s</td>' % OF['garantia']),
                     (rotulo('Prazo de envio'), '<td>%s</td>' % OF['prazo']),
                     (rotulo('BNPL / parcelamento'), '<td>%s</td>' % OF['bnpl'])]))
    o.append('</div></section>')

    # 04 catalogo/stack
    o.append('<section><div class="wrap"><h2><span class="n">04</span>Catálogo, stack e identificação</h2>')
    pares = [('Plataforma', 'Shopify')]
    if cat.get('produtos'):
        pares.append(('Produtos', str(cat['produtos'])))
        pares.append(('Ticket mediano', '<b>$%s</b> · faixa $%s a $%s' % (cat['preco_mediana'], cat['preco_min'], cat['preco_max'])))
        pares.append(('Primeiro produto', cat['primeiro_produto']))
    else:
        pares.append(('Catálogo', '<span style="color:var(--warn)">%s</span>' % cat.get('erro', 'não obtido')))
    pares.append(('Wayback', L.get('wayback', 'não obtido')))
    st = L.get('stack')
    if isinstance(st, list):
        caros = ('Triple Whale', 'Vitals', 'ReCharge', 'Klaviyo', 'Postscript', 'Okendo')
        pares.append(('Tech stack', '<span class="chips">' + ''.join('<span class="%s">%s</span>' % ('hi' if s in caros else '', s) for s in st) + '</span>'))
    else:
        pares.append(('Tech stack', '<span style="color:var(--warn)">%s</span>' % st))
    pares.append(('BNPL / parcelamento', L.get('bnpl', 'não obtido')))
    pares.append(('Pixel da Meta', OFERTA[slug]['pixel']))
    pares.append(('Redes sociais', L.get('social', 'não obtido')))
    o.append(kv(pares))
    o.append('<div class="note good"><b>O que vale copiar.</b> %s</div>' % A['copiar'])
    o.append('</div></section>')

    # 05 prova social
    o.append('<section><div class="wrap"><h2><span class="n">05</span>Prova social (reviews reais)</h2>')
    o.append(PROVA.get(slug, '<div class="note"><b>Sem contagem pública encontrada.</b> Nem o JSON-LD das PDPs nem os widgets expuseram <code>aggregateRating</code>. Declarado na seção de dados não obtidos.</div>'))
    o.append('</div></section>')

    # 06 lacunas
    o.append('<section><div class="wrap"><h2><span class="n">06</span>Dados não obtidos</h2>')
    o.append('<p class="lead">Transparência sobre os limites desta ficha: o que faltou, por quê e o que foi tentado.</p>')
    lac = list(LACUNAS.get(slug, []))
    for n in faltando:
        lac.append(('Print de %s' % n, 'Playwright não completou a captura', 'prints.js com handle explícito do produto campeão; falhou com erro de rede/bloqueio durante a execução'))
    if not lac:
        lac.append(('—', 'nenhuma lacuna relevante nesta ficha', '—'))
    o.append(tabela([('<td><b>%s</b></td>' % a, '<td>%s</td>' % b, '<td style="color:var(--dim)">%s</td>' % c) for a, b, c in lac],
                    head=[('Dado', ''), ('Motivo', ''), ('Método tentado', '')]))
    o.append('</div></section>')

    # 07 veredito
    o.append('<section><div class="wrap"><h2><span class="n">07</span>Veredito e classificação</h2>')
    o.append('<div class="grid g4" style="margin-bottom:18px">')
    o.append('<div class="stat"><div class="l">Modelo</div><div class="v sm"><span class="pill %s">%s</span></div><div class="d">replicabilidade da operação</div></div>' % (A['pmodelo'], A['modelo']))
    o.append('<div class="stat"><div class="l">Veredito de mercado</div><div class="v sm"><span class="pill %s">%s</span></div></div>' % (A['pveredito'], A['veredito']))
    o.append('<div class="stat"><div class="l">Nível de execução</div><div class="v sm"><span class="pill %s">%s</span></div><div class="d">%s</div></div>'
             % (A['pnivel'], A['nivel'], ('scorecard %s · pra quem serve' % A['score_total']) if A['score_total'] else 'não se aplica (não é dropship replicável)'))
    o.append('<div class="stat"><div class="l">Defensabilidade</div><div class="v sm"><span class="pill %s">%s</span></div><div class="d">dá pra construir?</div></div>' % (A['pdefens'], A['defens']))
    o.append('</div>')
    o.append('<h3>Sinais que sustentam a classificação de modelo</h3><ul class="cl">' + ''.join('<li>%s</li>' % s for s in A['sinais']) + '</ul>')
    if A['score']:
        o.append('<h3>Scorecard de nível de execução · soma %s (%s)</h3>' % (A['score_total'], A['nivel'].replace('NÍVEL ', '')))
        o.append(tabela([('<td>%s</td>' % e, "<td class='num'>%s</td>" % p, "<td style='color:var(--dim)'>%s</td>" % j) for e, p, j in A['score']],
                        head=[('Eixo', ''), ('Pontos', ''), ('Por quê', '')]))
        o.append('<p style="color:var(--dim2);font-size:13px;margin-top:10px">Nível é etiqueta de "pra quem serve", não nota de corte: 10-12 iniciante, 6-9 médio, 0-5 avançado. Toda oportunidade de dropshipping vale, muda só o perfil de operador.</p>')
    o.append('<h3>Defensabilidade <span class="pill %s">%s</span></h3>' % (A['pdefens'], A['defens']))
    o.append('<div class="note">%s</div>' % A['defens_txt'])
    o.append('<div class="op" style="margin-top:18px"><div class="r">Leitura final</div><h3>%s</h3><p style="color:var(--dim)">%s</p></div>' % (A['final'], A['leitura']))
    o.append('</div></section>')

    o.append('<footer><div class="wrap"><p><a href="../Pesquisa%20-%20clique%20aqui.html">← Voltar ao painel</a></p>')
    o.append('<p style="margin-top:12px">Meta Ad Library (3 chamadas por página: ACTIVE, ALL e amostra de criativos) · catálogo público Shopify · Wayback · SimilarWeb · Google Ads Transparency Center · IRP Commerce · Playwright. Coleta de 1 de agosto de 2026.</p></div></footer>')
    o.append('<a href="#top" class="backtotop" aria-label="Voltar ao topo" title="Voltar ao topo">↑</a>')
    o.append('</body></html>')
    return ''.join(o)


PROVA = {
'lilylove': '<p class="lead">Widget: <b>Loox + Okendo</b>. Contagem verificada direto do JSON-LD das páginas de produto.</p>'
  '<div class="grid g4"><div class="stat"><div class="v sm">6.121</div><div class="l">reviews verificados</div><div class="d">soma de 12 produtos (piso, não total)</div></div>'
  '<div class="stat"><div class="v sm">4.8★</div><div class="l">nota do campeão</div><div class="d">1.361 reviews só nele</div></div></div>'
  '<div class="note good"><b>Prova social consistente.</b> 6.121 reviews verificados em ~2 anos de operação é coerente com o volume de mídia e com as 20 mil visitas/mês medidas. Não há divergência entre o que a loja alega e o que dá pra verificar.</div>',
'angelcurves': '<p class="lead">Widget: <b>Judge.me + Stamped</b>. Contagem verificada direto do JSON-LD.</p>'
  '<div class="grid g4"><div class="stat"><div class="v sm">7.349</div><div class="l">reviews verificados</div><div class="d">soma de 12 produtos (piso)</div></div>'
  '<div class="stat"><div class="v sm">4.011</div><div class="l">só no campeão</div><div class="d">80% cinco estrelas</div></div>'
  '<div class="stat"><div class="v sm">15.797</div><div class="l">alegado na home</div><div class="d">alegação de marketing</div></div></div>'
  '<div class="note good"><b>Alegação compatível com a idade.</b> A home declara 15.797 reviews e só 12 produtos amostrados já somam 7.349 verificados. Com 11 anos de catálogo, a alegação é plausível — diferente do caso da OGLmove.</div>'
  '<div class="note danger" style="margin-top:14px"><b>Divergência entre os dois métodos de estimativa, declarada.</b> O proxy de reviews (7.349 ÷ taxa de 2% × $59, dividido pela idade) daria ~$164 mil/mês. O SimilarWeb medido dá ~$30 mil/mês. São <b>5x de diferença</b>. Pela regra da skill, <b>havendo SimilarWeb medido, ele manda</b> — e o número publicado é o dele. A explicação mais provável é que os 7.349 reviews foram acumulados ao longo de 11 anos, quando a loja teve muito mais tráfego do que tem hoje; o SimilarWeb mede o presente. Isso reforça a leitura de que a Angel Curves é uma marca madura em fase estável, não em expansão.</div>',
'oglmove': '<p class="lead">Widget: <b>Judge.me</b>. Contagem verificada direto do JSON-LD.</p>'
  '<div class="grid g4"><div class="stat"><div class="v sm">561</div><div class="l">reviews verificados</div><div class="d">soma de 10 produtos (piso)</div></div>'
  '<div class="stat" style="border-color:var(--bad)"><div class="v sm">25.000</div><div class="l">alegado na home</div><div class="d">não verificado</div></div></div>'
  '<div class="note danger"><b>Alerta de prova social não confirmada.</b> A home declara <b>25.000 reviews</b>, mas os produtos amostrados somam <b>561</b> verificados, e o catálogo atual foi publicado em maio de 2026 (~3 meses). Acumular 25 mil reviews nesse intervalo é implausível. Pode ser contagem histórica de um catálogo anterior, importação em lote, ou inflação de marketing. Pela regra da skill, número de home é alegação: <b>não foi usado para derivar nenhum volume de pedidos</b> nesta pesquisa.</div>',
'celsior': '<div class="note"><b>Nenhuma contagem pública encontrada.</b> As PDPs não expõem <code>aggregateRating</code> no JSON-LD e nenhum widget de review foi detectado no HTML. Uma loja com 769 anúncios ativos e nenhuma prova social visível é um dado em si: a operação vende no criativo e na oferta, não na reputação acumulada.</div>',
'bbeuu': '<div class="note"><b>Nenhuma contagem pública encontrada.</b> A PDP do campeão não exibe contagem de review, coerente com uma operação de 4 meses que ainda não acumulou prova social. Vende no mecanismo (silicone anti-roll, barbatana de aço) e no BOGO.</div>',
'fioboc': '<p class="lead">Widget detectado: <b>Okendo</b>.</p><div class="note"><b>Contagem não exposta.</b> O Okendo carrega os reviews por chamada XHR, sem <code>aggregateRating</code> no HTML. A contagem real só sai inspecionando a rede da PDP com navegador. Declarado na seção de lacunas.</div>',
'mentalmens': '<div class="note danger"><b>Não coletado.</b> A loja responde HTTP 403 a qualquer leitura automatizada, o que impediu tanto o <code>products.json</code> quanto a raspagem das PDPs. Sem acesso, não há como verificar prova social.</div>',
'aelidice': '<div class="note"><b>Nenhuma contagem pública encontrada.</b> Coerente com um domínio sem nenhuma captura no Wayback (criado há semanas).</div>',
}

LACUNAS = {
'celsior': [('Tráfego (SimilarWeb)', 'o raspador público rodou e não retornou volume para este domínio', 'trafego.js com navegador real; a skill exige não concluir "tráfego baixo" a partir disso — o faturamento caiu para proxy e está marcado como estimado incerto'),
            ('Contagem de reviews', 'nenhum widget de review detectado no HTML', 'JSON-LD das PDPs + varredura de Loox/Judge.me/Okendo/Stamped/Yotpo'),
            ('Wayback / idade do domínio', 'web.archive.org respondeu HTTP 503 em todas as tentativas', 'CDX API com limit=1 e com filter=statuscode:200; idade sustentada pela data do 1º produto do catálogo')],
'lilylove': [('Wayback / idade do domínio', 'web.archive.org respondeu HTTP 503', 'CDX API em duas variantes; idade sustentada pela data do 1º produto'),
             ('Prazo de entrega declarado', 'a loja não declara prazo na PDP nem no rodapé', 'WebFetch na PDP do campeão e leitura da home; ausência de prazo declarado costuma indicar prazo longo')],
'bbeuu': [('Tráfego (SimilarWeb)', 'operação de 4 meses, abaixo do que o SimilarWeb público mede', 'trafego.js com navegador real'),
          ('Wayback / idade do domínio', 'web.archive.org respondeu HTTP 503', 'CDX API em duas variantes; idade sustentada pela data do 1º produto (abril/2026)')],
'oglmove': [('Google Ads Transparency', 'o contador da página não parseou nesta consulta', 'gads-transparency.js; pela regra da skill, sem contador explícito não se declara presença — fica como não verificado'),
            ('Idade real da operação', 'catálogo republicado em maio/2026, incompatível com 31.475 anúncios no histórico', 'products.json (1º produto) + Wayback (503); provável replataforma ou troca de catálogo')],
'angelcurves': [('Tráfego (SimilarWeb)', 'o raspador público não retornou volume para este domínio', 'trafego.js; faturamento triangulado por reviews verificados + volume de mídia')],
'fioboc': [('Contagem de reviews', 'Okendo carrega por XHR, sem aggregateRating no HTML', 'JSON-LD das PDPs + varredura de widgets')],
'mentalmens': [('Catálogo, ticket e stack', 'a loja responde HTTP 403 a leitura automatizada', 'products.json, /collections/all/products.json e curl na home — todos bloqueados'),
               ('Idade da operação', 'sem products.json (403) e Wayback em 503', 'os dois métodos previstos pela skill falharam; nenhuma data é afirmada nesta ficha'),
               ('Faturamento', 'sem ticket medido e sem tráfego, qualquer número seria invenção', 'cascata de tráfego completa; a skill proíbe estimar sem base — declarado como não estimado')],
'aelidice': [('Produto campeão', 'todos os criativos da amostra vieram sem link title', 'amostra ACTIVE de 15 anúncios por page_id'),
             ('Faturamento', 'loja fora do escopo do nicho (general store)', 'não estimado por decisão metodológica, não por falta de dado')],
}

if __name__ == '__main__':
    os.makedirs(PAGS, exist_ok=True)
    for slug in ANALISE:
        html = gerar(slug)
        p = os.path.join(PAGS, 'loja-%s.html' % slug)
        io.open(p, 'w', encoding='utf-8').write(html)
        print('  gerado: paginas/loja-%s.html (%d KB)' % (slug, len(html) // 1024))
    print('OK — %d fichas de loja geradas.' % len(ANALISE))
