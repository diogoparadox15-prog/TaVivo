"""Catálogo de +22 manuais/livros focados em Lockdown, Offline, Redes Locais e Reconstrução (0176.md–0197.md).

Construído por Capitain Of Cruzades.
"""

LOCKDOWN_SOURCES = [
    (
        "lockdown-isolamento",
        "Lockdown, Quarentena Domiciliar, Saúde em Confinamento e Ensino Offline (PT-BR)",
        "lockdown",
        "ptbr-v3",
        "Domínio Público / Referência OMS, CDC e Educação Domiciliar",
    ),
    (
        "redes-offline-dados",
        "Redes Sem Internet, Kiwix/Mapas Offline, Rádio Digital e Manutenção de Hardware (PT-BR)",
        "comms",
        "ptbr-v3",
        "Domínio Público / Software Livre e Radioamadorismo",
    ),
    (
        "livros-reconstrucao-oficios",
        "Ofícios Domésticos, Produção Caseira e Sínteses de Livros Clássicos (PT-BR)",
        "culture",
        "ptbr-v3",
        "Sínteses Educacionais e Conhecimento Técnico Tradicional",
    ),
]

LOCKDOWN_MANUALS = [
    # === FONTE A: LOCKDOWN & ISOLAMENTO (0176 - 0182) ===
    (
        "0176.md",
        "lockdown-isolamento",
        "Protocolo de Quarto de Isolamento (Quarentena Domiciliar para Doenças Contagiosas)",
        """# Protocolo de Quarto de Isolamento (Quarentena Domiciliar para Doenças Contagiosas)

1. ESCOLHA E PREPARAÇÃO DO QUARTO:
   - Escolha um quarto com janela para o exterior e, se possível, banheiro exclusivo. Se o banheiro for compartilhado, desinfete maçanetas, torneira e descarga após cada uso do paciente com solução de água sanitária (1 colher de sopa de hipoclorito 2,5% por litro de água).
   - Retire tapetes, cortinas pesadas e objetos difíceis de limpar. Mantenha a porta fechada e a janela aberta sempre que o clima permitir (ventilação cruzada dilui carga viral).

2. FLUXO DE AR E VEDAÇÃO:
   - Coloque uma toalha úmida ou rolo de pano na fresta inferior da porta se não houver exaustor para o exterior.
   - Se houver ventilador, aponte-o para SOPRAR O AR PARA FORA pela janela (cria pressão negativa leve dentro do quarto, evitando que o ar contaminado escape para o corredor).

3. CUIDADOR ÚNICO E PARAMENTAÇÃO:
   - Defina apenas 1 adulto saudável (sem comorbidades) para entrar no quarto.
   - Use máscara bem ajustada (N95/PFF2 ou dupla cirúrgica), óculos de proteção e avental/camisa longa dedicada que fica pendurada do lado interno/entrada. Lave mãos e antebraços com água e sabão por 40 segundos ao sair.
   - Pratos, talheres e roupas do doente: não compartilhe; lave com água quente e sabão comum e seque bem ao sol.
""",
    ),
    (
        "0177.md",
        "lockdown-isolamento",
        "Qualidade do Ar Interno, Ventilação Segura e Purificador Caseiro (Caixa Corsi-Rosenthal)",
        """# Qualidade do Ar Interno, Ventilação Segura e Purificador Caseiro (Caixa Corsi-Rosenthal)

1. POR QUE O AR PARADO EM LOCKDOWN ADOECE:
   - Ambientes fechados acumulam CO2 (causa dor de cabeça e fadiga), mofo, poeira fina, fumaça e aerossóis infecciosos.
   - Regra básica: abra janelas opostas por 10 a 15 minutos a cada 2 horas para troca completa de ar, mesmo em dias frios.

2. PURIFICADOR DE AR CASEIRO DE ALTA EFICIÊNCIA (CORSI-ROSENTHAL):
   - Materiais: 1 ventilador quadrado (box fan de 40–50 cm), 4 filtros de ar plissados MERV-13 (ou filtros de ar-condicionado/HEPA disponíveis), papelão e fita silver tape larga.
   - Montagem em cubo: forme as 4 paredes laterais com os filtros (setas de fluxo de ar apontando PARA DENTRO), use papelão grosso como base e o ventilador como tampa superior soprando o ar filtrado PARA CIMA/FORA, vedando todas as quinas com fita.
   - Desempenho: retém poeira, fumaça de queimada, pólen e grande parte das partículas respiratórias com custo muito menor que purificadores comerciais.

3. CONTROLE DE UMIDADE E MOFO:
   - Mantenha armários desencostados 5 cm da parede. Em umidade alta, use recipientes com cloreto de cálcio ou carvão vegetal seco (em balde perfurado) e exponha colchões/travesseiros ao sol semanalmente.
""",
    ),
    (
        "0178.md",
        "lockdown-isolamento",
        "Gestão de Lixo, Compostagem Sem Cheiro e Controle de Pragas em Apartamento Fechado",
        """# Gestão de Lixo, Compostagem Sem Cheiro e Controle de Pragas em Apartamento Fechado

1. SEPARAÇÃO DE LIXO QUANDO A COLETA PARA:
   - NUNCA misture lixo orgânico (restos de comida) com lixo seco (plástico, papel, lata). O chorume + ar gera mau cheiro, larvas de mosca e atrai baratas e ratos em 48 horas.
   - Lave rapidamente embalagens recicláveis com água de reuso antes de amassar e guardar em sacos fechados.

2. DESTINO DO ORGÂNICO SEM COLETA (BOKASHI / MINHOCÁRIO / SECAGEM):
   - Secagem ao sol/ar: espalhe cascas de frutas e vegetais em bandeja ao sol ou local ventilado até desidratarem — viram matéria seca sem odor que ocupa 10% do volume.
   - Balde hermético (fermentação tipo Bokashi): alterne restos vegetais picados com fina camada de farelo/serragem seca e uma pitada de açúcar + borra de café/iogurte, compactando para tirar o ar e mantendo tampa bem vedada.
   - Restos de carne/osso em apartamento sem coleta: congele se houver energia, ou salgue fortemente em saco duplo bem lacrado longe do sol.

3. BARREIRA CONTRA PRAGAS EM CONFINAMENTO:
   - Vede frestas embaixo de portas e ralos com tela fina; mantenha todos os grãos em vidros ou garrafas PET fechadas. Armadilha simples de barata: pote com vaselina na borda interna e isca de pão com açúcar no fundo.
""",
    ),
    (
        "0179.md",
        "lockdown-isolamento",
        "Rotina Física, Prevenção de Trombose, Vitamina D e Saúde Postural em Confinamento",
        """# Rotina Física, Prevenção de Trombose, Vitamina D e Saúde Postural em Confinamento

1. RISCO SILENCIOSO DO CONFINAMENTO (TROMBOSE E ATROFIA):
   - Ficar sentado ou deitado muitas horas seguidas reduz a circulação das pernas, aumentando risco de coágulos (TVP), dor lombar e perda rápida de massa muscular.
   - Regra 50/5: a cada 50 minutos sentado, levante e caminhe/alongue por 5 minutos. Faça flexões de tornozelo ("bomba da panturrilha") 20 vezes a cada hora.

2. TREINO COMPLETO EM 2 METROS QUADRADOS (SEM EQUIPAMENTO):
   - Circuito diário de 20 minutos (3 a 4 voltas, descanso de 60s):
     * Agachamento livre: 15–20 repetições (força de pernas e circulação).
     * Flexão de braço (no chão ou apoiado na parede/mesa para iniciantes): 10–15 repetições.
     * Prancha abdominal (cotovelos no chão): 30–45 segundos (protege a coluna).
     * Elevação de panturrilha em pé: 25 repetições.
     * Polichinelo ou corrida parada com joelho alto: 45 segundos (cardiorrespiratório).

3. SOL, VITAMINA D E CICLO DO SONO:
   - Tome 15 a 20 minutos de sol direto nos braços/pernas (sem vidro na frente — o vidro bloqueia os raios UVB!) entre 10h e 15h na janela ou varanda.
   - Acorde no mesmo horário todos os dias, evite telas 1h antes de dormir e mantenha o quarto totalmente escuro à noite.
""",
    ),
    (
        "0180.md",
        "lockdown-isolamento",
        "Ensino Domiciliar de Emergência (Homeschooling Offline para Crianças e Adolescentes)",
        """# Ensino Domiciliar de Emergência (Homeschooling Offline para Crianças e Adolescentes)

1. ESTRUTURA EM TEMPOS DE CRISE (MENOS ESTRESSE, MAIS CONSTÂNCIA):
   - Em lockdown ou fechamento de escolas, crianças precisam de previsibilidade. Bastam **2 a 3 horas pela manhã** de estudo focado (o resto do dia envolve leitura, ofícios práticos na casa e brincadeiras offline).

2. PLANO DE CURRÍCULO ESSENCIAL SEM INTERNET:
   - **Alfabetização e Leitura (6–10 anos):** 30 min de leitura em voz alta todos os dias (use livros físicos, Bíblia, contos ou textos do TaVivo) + cópia de 1 parágrafo à mão e resumo oral do que entendeu.
   - **Matemática Prática:** tabuada decorada, 4 operações no papel, frações e regra de três usando receitas de cozinha, medição de água/grãos e cálculo de horas.
   - **Ciências e Ofícios Reais (10–17 anos):** horta em garrafa/balde, culinária básica, costura, primeiros socorros simples, leitura de mapas e história/geografia pela biblioteca offline.

3. DIÁRIO DE BORDO DA CRIANÇA:
   - Dê um caderno para cada criança anotar a data, o clima do dia, algo que aprendeu e um desenho. Isso reduz ansiedade, treina escrita e cria registro emocional saudável durante o confinamento.
""",
    ),
    (
        "0181.md",
        "lockdown-isolamento",
        "Controle de Ruído, Privacidade Doméstica e Protocolos de Entrada/Saída em Contágio",
        """# Controle de Ruído, Privacidade Doméstica e Protocolos de Entrada/Saída em Contágio

1. ZONA DE DESCONTAMINAÇÃO NA PORTA DE ENTRADA (AIRLOCK CASEIRO):
   - Ao precisar sair em cenário epidêmico/químico, deixe na entrada: tapete com solução de água sanitária diluída (ou álcool 70%), caixa plástica para sapatos (nunca entre em casa calçado), borrifador de álcool 70% e saco para roupas externas.
   - Ordem ao chegar: retire sapatos → tire máscara pelas alças sem tocar na frente → coloque roupa externa em saco/balde com sabão → lave mãos, punhos e rosto antes de tocar em qualquer móvel ou familiar.

2. CONVIVÊNCIA E CONTROLE DE RUÍDO EM CONFINAMENTO PROLONGADO:
   - Conflitos explodem quando falta espaço privado. Crie "horários de silêncio" (ex.: 14h–15h leitura individual) e sinal visual na porta quando alguém precisa de 30 minutos sozinho.
   - Evite discussões graves à noite ou com fome/cansaço extremo; decisões familiares importantes devem ser tomadas de manhã após hidratação e refeição.
""",
    ),
    (
        "0182.md",
        "lockdown-isolamento",
        "Saúde Bucal Prolongada Sem Dentista (Restauração Temporária, Abscesso e Emergência)",
        """# Saúde Bucal Prolongada Sem Dentista (Restauração Temporária, Abscesso e Emergência)

1. PREVENÇÃO QUANDO ACABA A PASTA DE DENTE:
   - O que limpa o dente é a **escovação mecânica + fio dental**, não a espuma. Sem pasta, escove com água limpa e uma pitada mínima de bicarbonato de sódio (no máximo 2–3x/semana para não desgastar o esmalte) ou apenas água + escova macia.
   - Fio dental improvisado: linha de costura limpa ou fibra fina desfiada de tecido limpo (com cuidado para não cortar a gengiva).

2. RESTAURAÇÃO QUE CAIU E DOR AGUDA DE CÁRIE:
   - Limpe a cavidade com água morna e sal. Para tapar provisoriamente até conseguir dentista: use massa restauradora provisória de farmácia (óxido de zinco + eugenol / "obturador temporário") ou, em último caso, pequena bolinha de cera de abelha/parafina limpa apenas para evitar entrada de comida e vento frio.
   - Alívio tópico da dor: óleo de cravo-da-índia (eugenol) em mínima quantidade no algodão dentro do dente (não engula nem queime a gengiva).

3. ABSCESSO DENTÁRIO (INCHAÇO NO ROSTO E FEBRE — RISCO REAL!):
   - NUNCA aplique compressa quente por fora do rosto (espalha a infecção) nem fure a gengiva com agulha suja!
   - Faça bochechos frequentes com água morna e sal, mantenha hidratação e analgésico. Se houver inchaço subindo para o olho, pescoço ou dificuldade para engolir/respirar: emergência médica imediata (risco de angina de Ludwig / sepse).
""",
    ),
    # === FONTE B: REDES OFFLINE, DADOS E HARDWARE (0183 - 0189) ===
    (
        "0183.md",
        "redes-offline-dados",
        "Rede Wi-Fi Local Sem Internet (Compartilhando o TaVivo e Arquivos na Vizinhança)",
        """# Rede Wi-Fi Local Sem Internet (Compartilhando o TaVivo e Arquivos na Vizinhança)

1. ROTEADOR WIFI FUNCIONA SEM INTERNET:
   - Mesmo quando o cabo da operadora morre, qualquer roteador Wi-Fi ligado na tomada (ou em bateria 12V + inversor/conversor 12V/9V) cria uma rede local (LAN) entre celulares e notebooks a até 30–80 metros!

2. COMPARTILHANDO O TAVIVO NA REDE LOCAL:
   - O servidor do TaVivo já escuta em `0.0.0.0:9876`. Descubra o IP local do seu PC (`ipconfig` no Windows ou `ip a` no Linux/Mac, ex.: `192.168.0.105`).
   - Qualquer celular da família ou vizinho conectado ao mesmo Wi-Fi sem internet abre o navegador em `http://192.168.0.105:9876` e usa toda a biblioteca e a I.A. do PC!

3. ROTEADOR PORTÁTIL COM HOTSPOT DO CELULAR (SEM DADOS MÓVEIS):
   - Ligue o **Roteador Wi-Fi (Hotspot)** de um celular mesmo em Modo Avião / sem chip (em aparelhos que permitem) ou sem internet: outros aparelhos se conectam via Wi-Fi para trocar arquivos via app local (LocalSend / Snapdrop / servidor Python `python3 -m http.server 8000`).
""",
    ),
    (
        "0184.md",
        "redes-offline-dados",
        "Kiwix, Wikipédia Offline, Mapas Offline (OsmAnd/Organic Maps) e Enciclopédias em Pendrive",
        """# Kiwix, Wikipédia Offline, Mapas Offline (OsmAnd/Organic Maps) e Enciclopédias em Pendrive

1. POR QUE GUARDAR MAPAS E ENCICLOPÉDIAS ANTES DO APAGÃO:
   - O Google Maps apaga o cache depois de alguns dias/semanas e perde busca de rotas sem rede. Tenha sempre arquivos `.zim` e mapas vetoriais gravados localmente.

2. KIT DE CONHECIMENTO OFFLINE RECOMENDADO (GRÁTIS):
   - **Kiwix (`kiwix.org`):** leitor gratuito para PC e Android que abre arquivos `.zim`:
     * Wikipédia em Português (versão *nopic* sem fotos ocupa ~10–14 GB; versão completa ~30+ GB; *mini* só introduções ~2–3 GB).
     * **WikiMed** (enciclopédia médica offline), **Wikivoyage** (guias de cidades) e **Project Gutenberg** (milhares de livros clássicos em domínio público).
   - **Mapas Vetoriais Offline (OpenStreetMap):**
     * **Organic Maps** ou **OsmAnd** no Android: baixe o mapa completo do seu estado (ex.: São Paulo, Minas, Rio Grande do Sul ocupa ~200–700 MB). Funciona 100% com o chip GPS do celular mesmo em Modo Avião, mostrando ruas, trilhas, rios, hospitais e rotas a pé/carro sem internet!
""",
    ),
    (
        "0185.md",
        "redes-offline-dados",
        "Comunicação Sem Operadora: Walkie-Talkie PMR/FRS e Rede Mesh LoRa (Meshtastic)",
        """# Comunicação Sem Operadora: Walkie-Talkie PMR/FRS e Rede Mesh LoRa (Meshtastic)

1. WALKIE-TALKIE COMUM (BAOFENG / MOTOROLA TALKABOUT):
   - Alcance real: 500 m a 2 km em cidade densa; até 5–15 km em campo aberto ou de morro para morro.
   - Dica de economia de bateria: combine **janelas de horário** fixas com a família (ex.: ligar o rádio por 5 minutos às 08h, 12h, 18h e 21h em ponto no Canal combinado), em vez de deixar ligado o dia inteiro gastando pilha.
   - Nunca transmita informações sensíveis (endereço exato, estoque, rotina) em canais abertos — qualquer rádio próximo escuta!

2. REDE MESH LORA / MESHTASTIC (MENSAGENS DE TEXTO SEM TORRE):
   - Usa plaquinhas baratas (ESP32/nRF52 + LoRa 915 MHz no Brasil) ligadas via Bluetooth ao celular.
   - Envia mensagens de texto criptografadas e localização GPS a quilômetros de distância, saltando de aparelho em aparelho (*mesh*) sem internet e sem operadora, consumindo bateria mínima (dura dias em powerbank).
""",
    ),
    (
        "0186.md",
        "redes-offline-dados",
        "Recepção de Sinais de Emergência: Rádio AM/FM/Ondas Curtas e SDR (RTL-SDR)",
        """# Recepção de Sinais de Emergência: Rádio AM/FM/Ondas Curtas e SDR (RTL-SDR)

1. QUANDO TODA REDE LOCAL CAI, ONDAS CURTAS (SW) E AM CHEGAM LONGE:
   - Rádios FM locais (~88–108 MHz) alcançam 30–80 km e podem sair do ar em apagão local.
   - Rádios AM (~530–1700 kHz) e **Ondas Curtas / Shortwave (3–30 MHz)** viajam centenas ou milhares de quilômetros refletindo na ionosfera, principalmente à noite — trazendo notícias de outros estados e países mesmo em colapso nacional.
   - Antena improvisada para SW: prenda 5 a 10 metros de fio de cobre fino na antena telescópica do rádio e estique pela janela/árvore (retire em tempestade de raios!).

2. RÁDIO DEFINIDO POR SOFTWARE (RTL-SDR NO PC OU ANDROID):
   - Um dongle USB RTL-SDR (~R$ 150–250) com software offline (SDR++ / SDRSharp) transforma notebook ou celular OTG em receptor de espectro amplo (24 MHz a 1.700 MHz): escuta aviação (AM 118–137 MHz), VHF marítimo (156 MHz), radioamadores (144 MHz / 430 MHz) e satélites meteorológicos NOAA APT.
""",
    ),
    (
        "0187.md",
        "redes-offline-dados",
        "Criptografia Simples, Backup de Senhas em Papel e Segurança Digital em Crises",
        """# Criptografia Simples, Backup de Senhas em Papel e Segurança Digital em Crises

1. O RISCO DE PERDER ACESSO TUDO DE UMA VEZ:
   - Se o celular quebrar ou o gerenciador de senhas na nuvem ficar inacessível, você perde acesso a bancos, documentos e backups.
   - Tenha um **caderno físico** em local seguro (ou cofre) com: senhas mestras, PIN de cartões/chips, códigos de recuperação 2FA (aqueles códigos de 8 dígitos de backup) e e-mails principais.

2. CRIPTOGRAFIA OFFLINE DE ARQUIVOS SENSÍVEIS:
   - **VeraCrypt** (gratuito, código aberto): cria um "cofre" criptografado (arquivo único) dentro de qualquer pendrive para guardar fotos de documentos, escrituras e chaves privadas.
   - **7-Zip (AES-256):** compacta pastas com senha forte e criptografia de nomes de arquivo.
   - Regra de backup **3-2-1**: 3 cópias dos dados críticos, em 2 mídias diferentes (ex.: notebook + pendrive metálico), sendo 1 guardada fora de casa (ou em lata Faraday).
""",
    ),
    (
        "0188.md",
        "redes-offline-dados",
        "Manutenção Básica de Notebooks, Celulares, Cabos e Pendrives Sem Assistência",
        """# Manutenção Básica de Notebooks, Celulares, Cabos e Pendrives Sem Assistência

1. LIMPEZA DE PORTAS DE CARGA E CONTATOS (RESOLVE 60% DOS "DEFEITOS"):
   - Celular não carrega ou cabo cai fácil: quase sempre é fiapo de bolso compactado no fundo da porta USB-C. Desligue o aparelho e limpe suavemente com palito de dente de madeira/plástico fino (NUNCA use agulha metálica — fecha curto nos pinos!).
   - Oxidação em contatos de pilha/bateria: limpe com cotonete levemente umedecido em álcool isopropílico ou vinagre branco (seque muito bem antes de ligar) ou borracha escolar branca.

2. BATERIA E SUPERAQUECIMENTO DE NOTEBOOK/CELULAR:
   - Em calor extremo ou uso intenso de IA local, eleve a traseira do notebook 2 cm com tampinhas para circular ar por baixo.
   - Nunca deixe bateria de lítio descarregar a 0% por meses (estraga permanentemente) nem carregue acima de 45°C ao sol. Ideal para guardar reserva: ~60–70% de carga em local fresco.
""",
    ),
    (
        "0189.md",
        "redes-offline-dados",
        "Impressão, Encadernação Caseira e Arquivo Físico à Prova de Água e Umidade",
        """# Impressão, Encadernação Caseira e Arquivo Físico à Prova de Água e Umidade

1. O PAPEL NÃO FICA SEM BATERIA:
   - Mesmo com o TaVivo no celular e no pendrive, tenha impresso em papel o essencial de resposta imediata: telefones de emergência, alergias/tipo sanguíneo da família, mapa rodoviário do estado, tabela de doses pediátricas e guia de RCP/hemorragia.

2. PROTEÇÃO CONTRA ÁGUA E UMIDADE:
   - Plastificação a quente ou a frio (papel contact transparente frente e verso deixando 1 cm de borda).
   - Sem plastificadora: guarde folhas em sacos zip duplos com um pacotinho de sílica gel ou 1 colher de arroz cru seco dentro de envelope selado.

3. ENCADERNAÇÃO DE CAMPO SEM GRAMPEADOR:
   - Fure a margem esquerda de até 30 folhas em 3 pontos com prego/agulha grossa e passe barbante ou fio dental encerado dando laço firme (permite abrir o manual plano no chão sem as folhas voarem ao vento).
""",
    ),
    # === FONTE C: OFÍCIOS DOMÉSTICOS, PRODUÇÃO & LIVROS CLÁSSICOS (0190 - 0197) ===
    (
        "0190.md",
        "livros-reconstrucao-oficios",
        "Encanamento Residencial de Emergência: Desentupimento, Vedação de Canos e Bomba Manual",
        """# Encanamento Residencial de Emergência: Desentupimento, Vedação de Canos e Bomba Manual

1. VAZAMENTO EM CANO DE PVC OU ROSCA SEM REGISTRO NOVO:
   - Feche o registro geral e seque totalmente a área externa do cano (cola e fita não grudam no molhado!).
   - Remendo rápido de pressão: aplique massa epóxi bicomponente (Durepoxi) pressionando bem ao redor do furo/trinca e enrole por cima várias voltas bem esticadas de câmara de ar de bicicleta (borracha tensionada) + abraçadeira de aço ou arame recozido torcido.
   - Vazamento em rosca: desrosqueie, limpe e dê 8 a 12 voltas de fita veda-rosca no sentido horário (mesmo sentido em que a peça aperta).

2. DESENTUPIMENTO DE PIA E VASO SEM PRODUTOS CÁUSTICOS:
   - Água quase fervendo + detergente neutro (para gordura em pia de cozinha — cuidado com canos de PVC muito finos: use água quente suportável, não fervendo a 100°C).
   - Desentupidor manual ou garrafa PET de 2L cortada ao meio usada como êmbolo; para cabelo/sólidos, use arame firme com ponta dobrada em gancho ("pesca").
""",
    ),
    (
        "0191.md",
        "livros-reconstrucao-oficios",
        "Elétrica Residencial Segura: Disjuntores, Curto-Circuito, Inversor 12V e Aterramento",
        """# Elétrica Residencial Segura: Disjuntores, Curto-Circuito, Inversor 12V e Aterramento

1. QUANDO CAI A ENERGIA SÓ NA SUA CASA (QUADRO DE DISJUNTORES):
   - Desligue TODOS os disjuntores menores, ligue o disjuntor Geral e vá religando um circuito por vez até descobrir qual dispara (esse é o circuito em curto ou sobrecarga).
   - Se sentir cheiro de plástico queimado no quadro, DESLIGUE O GERAL imediatamente antes de inspecionar. Nunca substitua disjuntor por fio grosso ("gato" derrete a fiação dentro da parede e incendeia a casa).

2. USO SEGURO DE INVERSOR 12V → 110V/220V COM BATERIA:
   - **NUNCA ligue um inversor ou gerador na tomada da casa sem desligar o disjuntor geral da rua!** (Retroalimentação mata eletricistas na rua e queima o inversor quando a rede volta.)
   - Onda modificada vs Onda senoidal pura: inversores baratos (onda modificada) servem para lâmpadas LED, carregadores e TV; motores (geladeira, bomba d'água) exigem **onda senoidal pura** com folga de 3x na potência de pico.
""",
    ),
    (
        "0192.md",
        "livros-reconstrucao-oficios",
        "Alvenaria, Telhado e Vedação Rápida: Goteiras, Rachaduras e Isolamento Contra Vento",
        """# Alvenaria, Telhado e Vedação Rápida: Goteiras, Rachaduras e Isolamento Contra Vento

1. VEDAÇÃO DE GOTEIRAS EM TELHADO SEM TROCAR TELHA:
   - Telha quebrada ou furo pequeno: limpe a poeira seca, aplique manta asfáltica autoadesiva (fita alumínio para telhado) pressionando bem nas bordas, ou sele com silicone neutro / massa epóxi.
   - Solução de emergência imediata durante chuva: coloque lona plástica grossa por cima das telhas presas com tijolos/sacos de areia amarrados (nunca suba em telhado molhado ou com vento forte — espere passar!).

2. JANELA QUEBRADA E ISOLAMENTO TÉRMICO RÁPIDO:
   - Feche o vão com placa de compensado/madeira ou papelão grosso duplo revestido externamente com plástico/lona bem esticada e pregada com sarrafos nas bordas.
   - Em frio intenso, vede frestas de portas e janelas com tiras de tecido/espuma e reduza o ambiente aquecido para apenas 1 cômodo interno ("abrigo dentro de casa").
""",
    ),
    (
        "0193.md",
        "livros-reconstrucao-oficios",
        "Produção Caseira de Vinagre de Frutas, Álcool Sanitário e Fermento Biológico",
        """# Produção Caseira de Vinagre de Frutas, Álcool Sanitário e Fermento Biológico

1. VINAGRE CASEIRO A PARTIR DE FRUTAS OU RESTOS (MAÇÃ, ABACAXI, BANANA):
   - Passo 1 (Fermentação alcoólica): coloque cascas/polpa de fruta limpa em vidro grande, cubra com água filtrada/fervida fria + 2 colheres de açúcar por litro. Cubra a boca com pano limpo e elástico (precisa respirar, mas sem moscas!). Mexa diariamente por 10–14 dias até parar de borbulhar forte, coe e descarte o bagaço.
   - Passo 2 (Fermentação acética): deixe o líquido coado em vidro tampado com pano em local escuro/morno por 3 a 6 semanas até formar película na superfície ("mãe do vinagre") e ficar ácido ao paladar. Serve para conservas, tempero e limpeza.

2. FERMENTO DE BATATA / FRUTAS E SEGURANÇA DE DESTILAÇÃO:
   - Nunca tente produzir bebida destilada caseira sem controle rigoroso de temperatura e descarte de cabeça (metanol causa cegueira irreversível e morte!). Para desinfecção doméstica sem álcool comercial, priorize fervura, hipoclorito diluído e vinagre forte + sabão.
""",
    ),
    (
        "0194.md",
        "livros-reconstrucao-oficios",
        "Criação Urbana de Pequeno Porte: Codornas, Minhocário e Aquaponia Simples",
        """# Criação Urbana de Pequeno Porte: Codornas, Minhocário e Aquaponia Simples

1. CODORNAS EM QUINTAL OU VARANDA COBERTA (PROTEÍNA EM 45 DIAS):
   - Ocupam espaço mínimo (30x40 cm para 3–4 aves), não fazem barulho alto como galos, começam a botar ovos com ~42–45 dias de vida (~1 ovo por dia cada fêmea).
   - Cuidados vitais: proteção contra vento direto, chuva e gatos/ratos; água limpa sempre disponível e ração/mistura de milho moído + soja/verduras picadas + casca de ovo triturada (cálcio).

2. MINHOCÁRIO EM 3 BALDES (ADUBO LÍQUIDO E HÚMUS SEM CHEIRO):
   - Empilhe 3 baldes de 15–20L: os 2 de cima com furos no fundo e microfuros de ventilação na borda superior; o de baixo inteiro com torneirinha para coletar o biofertilizante líquido (diluir 1:10 em água antes de regar plantas).
   - Alimente as minhocas californianas apenas com restos vegetais crus picados + folhas secas/papelão sem tinta (nunca coloque carne, sal, óleo ou excesso de cítricos).
""",
    ),
    (
        "0195.md",
        "livros-reconstrucao-oficios",
        "Síntese de Clássicos da Autossuficiência: Walden (Thoreau) e John Seymour",
        """# Síntese de Clássicos da Autossuficiência: Walden (Thoreau) e John Seymour

1. WALDEN (HENRY DAVID THOREAU — SIMPLICIDADE VOLUNTÁRIA):
   - Lição central para crises: a verdadeira riqueza não está em acumular supérfluos, mas em reduzir ao mínimo o que você precisa para viver com dignidade e liberdade interior.
   - "Viver deliberadamente": conhecer os custos reais de alimento, abrigo, calor e silêncio torna o homem independente do luxo artificial e inabalável quando o mercado falha.

2. O LIVRO DA AUTOSSUFICIÊNCIA (JOHN SEYMOUR — PRINCÍPIOS PRÁTICOS):
   - Feche ciclos dentro da sua casa/terreno: restos vegetais viram composto → composto alimenta a horta → horta alimenta a família e as aves → esterco das aves volta para a horta.
   - Diversifique habilidades básicas (fazer pão, consertar ferramentas, conservar colheitas, trabalhar madeira) em vez de depender de uma única fonte externa para tudo.
""",
    ),
    (
        "0196.md",
        "livros-reconstrucao-oficios",
        "Síntese de Clássicos: Manual do Escoteiro (Baden-Powell) e Ética do Dever em Crises",
        """# Síntese de Clássicos: Manual do Escoteiro (Baden-Powell) e Ética do Dever em Crises

1. ESCOTISMO PARA RAPAZES (ROBERT BADEN-POWELL — "SEMPRE ALERTA"):
   - "Sempre Alerta" significa estar preparado mentalmente e tecnicamente ANTES do acidente acontecer — saber observar rastros, ler sinais do ambiente, dar nós corretos, acender fogo na chuva e prestar primeiros socorros sem pânico.
   - Lei da utilidade diária: em qualquer grupo em crise, a pessoa calma que resolve problemas pequenos (arruma água, improvisa abrigo, anima os mais fracos) torna-se naturalmente o pilar de liderança.

2. ÉTICA DO DEVER E PROTEÇÃO DOS MAIS FRACOS:
   - Crises extremas testam o caráter: a tentação do egoísmo ("cada um por si") destrói comunidades em dias; a disciplina, a palavra cumprida e a proteção prioritária de crianças, doentes e idosos mantêm o grupo vivo e humano.
""",
    ),
    (
        "0197.md",
        "lockdown-isolamento",
        "Primeiros Socorros Psicológicos em Luto, Perdas Graves e Reconstrução Pós-Crise",
        """# Primeiros Socorros Psicológicos em Luto, Perdas Graves e Reconstrução Pós-Crise

1. MODELO PAP (PRIMEIROS SOCORROS PSICOLÓGICOS — OMS): **OLHAR, OUVIR E CONECTAR**
   - **Olhar:** garanta primeiro a segurança física da pessoa em choque (tire-a de área de risco, ofereça água, cobertor e local calmo).
   - **Ouvir:** NÃO force ninguém a contar detalhes traumáticos. Apenas fique presente, ouça sem julgar e valide a dor (*"Sinto muito pelo que aconteceu, estou aqui com você agora"*). Evite frases prontas vazias (*"foi melhor assim"* ou *"não chore"*).
   - **Conectar:** ajude a pessoa a dar um único próximo passo concreto (falar com um familiar, comer algo leve, descansar, orar junto se desejar).

2. RETOMANDO O CONTROLE NA RECONSTRUÇÃO:
   - Divida o pós-crise em blocos de **24 horas**: o que precisa ser resolvido *hoje* (água, abrigo seguro, documentos, contato com família) vs o que pode esperar a próxima semana. Pequenas vitórias diárias devolvem o senso de agência e combatem a paralisia.
""",
    ),
]
