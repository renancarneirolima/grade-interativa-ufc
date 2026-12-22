# Grade Interativa UFC

Planejador de disciplinas com 74 matrizes da Universidade Federal do Ceará. Cada curso tem arte e paleta próprias. As cores que indicam conclusão, bloqueio e alertas seguem o mesmo padrão em toda a grade.

Abra `index.html` no navegador ou sirva a pasta com `python -m http.server`. Não requer instalação de dependências.

- O catálogo abre como índice por área; alterne para cartões se preferir ver as artes. Use **Pesquisar curso** para buscar pelo nome, com ou sem acentos. Para fixar um curso, abra a grade e selecione **Definir como meu curso**.
- Pressione `/` para pesquisar na tela atual. Na grade, busque pelo nome ou código da disciplina, use as setas da busca para percorrer os resultados e pressione `Enter` no campo para abrir a ficha. Use `Esc` para voltar.
- Em **Optativas**, use **Voltar ao catálogo** para retornar à lista com a busca preservada.

Preferência e planejamento são salvos neste navegador, com um plano separado por curso. O planejador lê os dados antigos quando necessário.

Para incluir outro curso, adicione os dados em `js/curriculos.js` ou em um arquivo próprio (como `js/mecanica.js`) e cadastre-o em `js/courses.js` com um identificador e prefixo de armazenamento próprios. As disciplinas seguem `[id, código, nome, semestre, créditos, horas, pré-requisitos, nota opcional]`. Componentes de contagem acumulada usam `"continuous"` no lugar do semestre. Optativas seguem `[nome, horas, código opcional, pré-requisitos opcionais, créditos opcionais]`.

Fonte de Produção: [matriz 2023.1, UFC Fortaleza](https://producao.ufc.br/wp-content/uploads/2025/04/curriculo-novo-2023.1.pdf). As 3.696 h incluem 3.136 h de disciplinas, estágio e TCC (224 h de extensão já incluídas), 80 h de atividades complementares, 160 h de UCEE e 320 h de optativas (até 128 h livres). A coordenação exige 2.700 h integralizadas para o [Estágio Supervisionado](https://producao.ufc.br/wp-content/uploads/2025/05/pop-009.pdf#page=6). Para o [TCC](https://producao.ufc.br/wp-content/uploads/2025/04/manual-tcc-depro-2025-versAo-final.pdf#page=2), o manual também exige Projeto de Graduação concluído e estágio concluído ou com matrícula ativa.

A divisão da carga horária fica em `js/cargas-horarias.js` na ordem `[aulas, laboratório/prática, extensão, EaD]`. As optativas usam identificadores estáveis, ligados ao código institucional quando disponível. Planos antigos são reconciliados pela tabela de migração; entradas sem correspondência confirmada ficam visíveis como históricas, sem contar para a matriz vigente. A interface exibe horas, não créditos. Nas optativas sem uma divisão confirmada, exibe só o total.

Fontes de Computação: [matriz 2024.1](https://engcomp.ufc.br/wp-content/uploads/2024/03/estrutura-curricular-2024.1.pdf) e [estrutura anterior](https://engcomp.ufc.br/wp-content/uploads/2020/11/estrutura-curricular-atualizada-nov2020.pdf) para optativas antigas marcadas como tal. Das 3.600 h, são 2.688 h de disciplinas, estágio e PFC (já com 96 h de extensão), 136 h complementares, 264 h na Unidade Curricular Especial de Extensão e 512 h de optativas (até 128 h livres). O [manual de estágio, art. 2º](https://engcomp.ufc.br/wp-content/uploads/2024/03/manualestagio-engcomp2.pdf#page=2) exige todas as obrigatórias do 1º ao 6º semestre, não apenas as seis disciplinas do 6º listadas no SIGAA. O [manual de PFC](https://engcomp.ufc.br/wp-content/uploads/2024/03/manual-de-projeto-final-de-curso-pfc-engenharia-de-computacao.pdf#page=1) orienta cursar Redação Científica simultaneamente a PFC I, embora o SIGAA não registre essa relação como correquisito.

Fonte de Mecânica: [PPC oficial da UFC, Quadros VII, X e XI](https://mecanica.ufc.br/wp-content/uploads/2023/12/ppc-2024.pdf#page=51). O mínimo de 3.600 h inclui 3.200 h das disciplinas, estágio e PFC, 64 h de atividades complementares, 80 h na Unidade Curricular Especial de Extensão e 256 h de optativas (até 128 h livres). As 280 h de extensão que fazem parte das disciplinas já estão incluídas na carga delas. Para atividades complementares, foi usado o total de 64 h confirmado no Quadro XI e na seção 4.8, em vez das 80 h da coluna de prática no Quadro X. O [SIGAA](https://si3.ufc.br/sigaa/public/curso/curriculo.jsf?lc=pt_BR&id=657476) confirma 54 obrigatórias e 33 optativas. Em Termodinâmica Aplicada, o SIGAA pede Cálculo II e Física I (o PPC lista só Cálculo II). Em Física III, o planejador mantém Física II conforme o Quadro X, embora o requisito não apareça no visualizador público do SIGAA. Monitoração e Diagnóstico de Máquinas consta no SIGAA com 64 h de aula; a ementa anterior indicava Dinâmica das Máquinas, então o requisito específico da matriz atual deve ser confirmado.

Fonte de Elétrica: [PPC vigente de Fortaleza](https://ccee.ufc.br/pt/ppc-do-curso/) e [catálogo do SIGAA](https://www.si3.ufc.br/sigaa/public/curso/curriculo.jsf?id=657475&lc=pt_BR). Das 3.788 h, são 2.848 h de disciplinas obrigatórias, estágio e TCC (já com 80 h de extensão), 64 h complementares, 576 h de optativas (até 192 h livres) e 300 h restantes de extensão. O planejador separa a extensão das optativas de sua carga letiva, sem contar as mesmas horas duas vezes. Os pré e correquisitos das 54 obrigatórias e 40 optativas seguem o [relatório detalhado da matriz 2023.1](https://ccee.ufc.br/wp-content/uploads/2025/05/ementas-2023.1-pagina1-2.pdf). Em Fundamentos e Expressão Gráfica de Projetos, o SIGAA lista 32 h de aula e 32 h de laboratório; o PPC lista 48 h e 16 h, respectivamente. A grade segue o SIGAA e mantém as 64 h totais.

Fonte de Alimentos: [PPC de 2026, Quadros 4.5–4.8](https://www.si3.ufc.br/sigaa/verProducao?idProducao=4026741&key=3cce86a98c6823c5f157a2d54edb8252#page=61) e [catálogo do SIGAA](https://si3.ufc.br/sigaa/public/curso/curriculo.jsf?id=657424&lc=pt_BR). O planejador usa o [currículo 2027.1](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=795568790&lc=pt_BR). Quem permanece no [ED206](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=33186100&lc=pt_BR) deve seguir essa estrutura anterior; o PPC prevê migração apenas após análise individual. Das 3.868 h, 3.204 h são disciplinas obrigatórias, estágio e projeto/TCC (já com 176 h de extensão); as demais são 120 h complementares, 224 h de ações de extensão e 320 h de optativas (até 64 h livres). Os Quadros 4.7 e 4.8 detalham a divisão das horas e os pré-requisitos das optativas. Para Instalações Industriais, valem os dois pré-requisitos listados no SIGAA e no Quadro 4.2: Operações Unitárias I e Desenho Técnico. Em Fundamentos de Físico-Química, o SIGAA confirma Cálculo Fundamental I além de Química Geral. A ficha de estágio detalha 180 h de prática; Desenho Técnico tem 32 h de aula e 32 h de prática, conforme o Quadro 4.2 e o ementário. As cargas totais não mudam.

Autor: Renan Lima

### Recursos da interface

As artes dos cursos (exceto Computação, Produção e Mecânica) e a fachada da Reitoria no topo são geradas por `tools/pranchas`: `python tools/pranchas/build.py` refaz as pranchas a partir das cores de `css/themes.css`, e `python tools/pranchas/reitoria.py assets/reitoria.svg` refaz a fachada.

As fontes [Manrope](https://github.com/googlefonts/manrope) e [Bricolage Grotesque](https://github.com/ateliertriay/bricolage) são servidas localmente sob a SIL Open Font License 1.1 ([Manrope](assets/fonts/OFL.txt), [Bricolage](assets/fonts/Bricolage-OFL.txt)). A barra de progresso adapta o [Progress do SmoothUI](https://github.com/educlopez/smoothui/blob/c3f0c815a544cec5a99938a8e4d9931883ec9fe6/packages/smoothui/components/progress/progress.radix.tsx) para HTML, CSS e JavaScript nativos sob a [licença MIT](assets/SmoothUI-LICENSE.txt).

### Testes

- Rode `node --test tests/matrix.test.cjs` para conferir cargas horárias e referências de pré-requisitos.
- Para os testes de interface, instale o Playwright de Python (`python -m pip install playwright`), prepare o Chromium (`python -m playwright install chromium`) e rode `bash tests/run-browser.sh`. A suíte abre perfis temporários e não altera os planos reais.

### Engenharia Ambiental e Sanitária

Fonte: [estrutura publicada pela coordenação (Fortaleza)](https://engeambiental.ufc.br/pt/estrutura-curricular/estrutura-curricular-2023/) e [PPC, Quadros XI, XIII e XVI e ementário](https://drive.google.com/file/d/1yxb_d5hVlDP0fXdNICJ1p-6X33Co-EEf/view). Total: 3.776 h = 3.280 h regulares, 64 h complementares, 176 h de extensão escolhida pelo estudante e 256 h optativas. As 202 h de extensão incorporadas às obrigatórias já integram as 3.280 h. O limite de livres usa 5% de 3.776 h, sem exceder a regra do PPC ao registrar horas inteiras (188 h).

O Quadro XI rege a divisão e os pré-requisitos de obrigatórias; as horas somadas dos componentes fecham com o total oficial. Há sete divergências de carga entre o Quadro XI e as páginas por semestre (TL0015, TL0021, TB0792, TD0034, TL0009, TK0294, TD0052); as ementas do mesmo PPC dão a segunda verificação. Geologia não exige Cálculo I no Quadro XI ou no ementário, mas a página do 3º semestre lista esse requisito. O identificador duplicado de Projeto Final I no 9º semestre foi resolvido pelo pré-requisito do 10º (TD0551). Projeto Temático III exige Projeto Temático II, escrito TL0046 erroneamente na página do 9º semestre. O laboratório de Eletrotécnica tem Eletrotécnica como correquisito. As 25 optativas constam no portal e no Quadro XIII; o aplicativo não assume que todos os requisitos delas foram confirmados.

### Engenharia Civil

Fonte: [matriz 2023.1 no SIGAA de Fortaleza](https://www.si3.ufc.br/sigaa/public/curso/curriculo.jsf?id=657474&lc=pt_BR) e [PPC, Quadros 4-8 e 4-9](https://www.si3.ufc.br/sigaa/verProducao?idProducao=2766544&key=cb4d980bbead023a8b88b71127a9a472#page=48). São 3.600 h: 3.056 h dos 62 componentes regulares (incluindo 180 h de extensão, 160 h de estágio e 32 h de PFC), 180 h na UCEE, 124 h complementares e 240 h optativas (até 120 h livres). O catálogo cobre as 65 optativas do Quadro 4-8. Horas de extensão das optativas ficam discriminadas, mas não são descontadas automaticamente da UCEE. Equivalências da última coluna do PPC não são pré-requisitos. Estágio exige todas as obrigatórias do 6º semestre; correquisitos simultâneos de Eletrotécnica, Projetos Integradores e PFC I são representados separadamente.

### Engenharia de Energias Renováveis

A [matriz 2026.1 do SIGAA](https://si3.ufc.br/sigaa/public/curso/curriculo.jsf?id=75776991&lc=pt_BR) e os [Quadros VIII, IX e XII do PPC](https://si3.ufc.br/sigaa/verProducao?idProducao=3788490&key=1e04228f6b704d6e994246c9e4955468#page=72) indicam 3.600 h: 3.056 h de disciplinas, estágio e PFC (com 200 h de extensão já contabilizadas), 64 h de atividades complementares, 160 h de atividades de extensão e 320 h de optativas (até 128 h livres).

O catálogo e os totais das 39 optativas seguem o SIGAA, que diverge do Quadro IX em dez entradas (três adicionais e sete cargas diferentes). O PFC é anual e seu cartão fica no 9º semestre. O planejador usa Metodologia Científica e Tecnológica (equivalência no Quadro XIII) e Projeto Integrador I (nome indicado no Quadro VIII); o SIGAA ainda lista dois códigos antigos. Confirme o requisito de Projeto Integrador I com a coordenação antes da matrícula.


### Engenharia de Telecomunicações

A matriz 2024.1 de Fortaleza segue o [SIGAA](https://si3.ufc.br/sigaa/public/curso/curriculo.jsf?lc=pt_BR&id=1994679) e o [PPC, Quadros IX, X e XIII](https://telecom.ufc.br/wp-content/uploads/2025/04/ppc-engtelecom-out2023-final.pdf#page=42). São 3.600 h: 2.416 h de componentes regulares (incluindo estágio e PFC), 48 h de Atividades Complementares, 368 h de UCEE e 768 h de optativas, das quais até 128 h livres. O catálogo contém 40 optativas. A divisão por componente usa o Quadro X quando o SIGAA não detalha; a soma teórica/prática do quadro-resumo diverge em 16 h da soma das linhas, sem diferença no total do curso.

Os pré e correquisitos das obrigatórias seguem a matriz do SIGAA; os das optativas seguem o Quadro X. O [manual de estágio](https://telecom.ufc.br/wp-content/uploads/2025/04/manual-de-estagio-2023.pdf) exige 2.520 h integralizadas. O [manual de PFC](https://telecom.ufc.br/wp-content/uploads/2025/04/manual-de-pfc-2023.pdf#page=3) detalha 2.960 h, obrigatórias até o 9º semestre e atividades complementares para PFC II. A grade estima as horas a partir do plano local, não consulta o histórico acadêmico.


### Engenharia Metalúrgica

Formação regular 2023.1 de Fortaleza, sem a Habilitação em Materiais. A [matriz da UFC](https://engmet.ufc.br/wp-content/uploads/2024/02/matriz-curricular-vigente-2023.1.pdf) e o [PPC, Quadros VII/X/XI/XII](https://engmet.ufc.br/wp-content/uploads/2024/02/projeto-pedagogico.pdf#page=59) fecham 3.600 h: 2.688 h regulares (com 144 h de extensão), 120 h de atividades complementares, 216 h de UCEE e 576 h de optativas (até 128 h livres). O catálogo SIGAA atual inclui 41 optativas, inclusive oito do eixo de Materiais; sua presença no catálogo regular não equivale a obter a habilitação. O plano mostra separadamente a exigência registrada no SIGAA de concluir ao menos uma ênfase (224 h em Gestão e Empreendedorismo ou 256 h em Metalurgia Extrativa, Metalurgia Física ou Processos de Fabricação). Essas horas estão dentro das 576 h optativas, não se somam a elas.

O estágio obrigatório é previsto no 10º semestre e, conforme o [manual](https://engmet.ufc.br/wp-content/uploads/2025/04/manual-de-estagio-supervisionado.pdf#page=4), só para antecipá-lo são exigidas pelo menos 1.800 h integralizadas. Projeto de Final de Curso II exige a conclusão do I.

### Engenharia Química

Formação regular 2023.1 de Fortaleza, sem a trilha de suplementação. O [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=746572810), o [PPC, Quadros 4.12–4.14](https://si3.ufc.br/sigaa/verProducao?idProducao=2778566&key=da8d946d081eea7fe6b0692d4e2956de#page=165) e a [Resolução 40/CONSUNI](https://normadigital.ufc.br/consuni/resolucao-no-40-consuni-de-29-de-setembro-de-2023/) fecham 3.600 h: 2.800 h de disciplinas obrigatórias (já com 32 h de extensão em Projeto Industrial I e II), 160 h de estágio, 48 h de TFC, 120 h complementares, 328 h de ações de extensão e 144 h optativas. O resumo do SIGAA lista as 144 h em conjunto; o Quadro 4.14(B.1) separa 112 h gerais e 32 h de Humanidades. O planejador guarda as duas metas separadas e não usa excedentes de um grupo para completar o outro. Não assume aproveitamento automático de optativas fora do catálogo.

São 53 componentes obrigatórios e 35 optativos no relatório atual. As optativas da área de petróleo que constam no catálogo não são obrigatórias na formação regular e não criam um curso separado. A divisão de Fundamentos e Expressão Gráfica, TFC, Segurança e Saúde Ocupacional e Engenharia dos Biomateriais segue o cadastro atual do SIGAA quando diverge do PPC. As 160 h de estágio aparecem como prática. O estágio é recomendado após o 5º semestre, sem bloqueio. O Quadro 4.12(J) aponta Projeto Industrial I para o TFC, mas o visualizador do SIGAA deixa o requisito vazio; a ficha mostra essa divergência sem bloquear. Optativas sem requisito confirmado exibem aviso na ficha.

### Biotecnologia

Bacharelado 2019.1 de Fortaleza, conforme o [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=69165520) e o [PPC da coordenação](https://biotecnologia.ufc.br/wp-content/uploads/2023/10/ppc-atualizado-biotenologia-novembro.pdf#page=47). São oito semestres no percurso padrão e 3.382 h: 2.256 h em disciplinas obrigatórias (14 h de extensão já incluídas), 320 h de estágio, 64 h de TCC, 96 h de atividades complementares, 326 h na UCEE e 320 h optativas (até 128 h livres). Os 43 componentes obrigatórios e 46 optativas seguem o catálogo atual; Biotecnologia de Organismos Aquáticos consta em uma tabela do PPC, mas não no relatório da matriz.

Estágio I exige as sete disciplinas do PPC. Estágio II e TCC exigem Estágio I. As duas optativas de economia cujos pré-requisitos não estão no catálogo exibem uma orientação para conferir com a coordenação, sem inventar equivalências. O prazo padrão é de oito semestres; acima dos 12 previstos na matriz, a grade avisa que os semestres extras servem apenas para simulação.

### Ciência da Computação

Bacharelado de Fortaleza, matriz 2024.1 conforme a [coordenação](https://cc.ufc.br/pt/sobre-o-curso/matriz-curricular/) e o [PPC, tabelas das pp. 61–66](https://si3.ufc.br/sigaa/verProducao?idProducao=3013580&key=c463d0294d7be8714c974f8fdd14b137#page=61). O plano abre com oito semestres. São 3.200 h: 2.144 h em 31 disciplinas obrigatórias, 64 h complementares, 672 h em optativas (até 192 h livres) e 320 h do Grupo de Componentes Específicos de Extensão. TCC de 96 h é optativo, sem estágio obrigatório.

O plano contém 115 optativas: as 114 da tabela da coordenação mais o TCC. Cada uma das nove disciplinas do grupo de extensão tem 80 h: 64 h de extensão e 16 h de aula. Cinco delas completam a meta automática, e só as horas de aula entram na meta geral de optativas, sem duplicação. As 16 h de extensão indicadas na ficha de Microprocessadores não substituem o grupo exigido. Códigos antigos de pré-requisitos de Banco de Dados e Física IV foram reconduzidos às disciplinas vigentes pelos nomes e posições no quadro do PPC. Nos demais casos, os pré-requisitos seguem a tabela atual da coordenação, inclusive as alternativas em Comunicação com Dados.

### Ciência de Dados

Bacharelado de Fortaleza, matriz 2024.1. O [SIGAA](https://si3.ufc.br/sigaa/public/curso/curriculo.jsf?lc=pt_BR&id=75287727) e a [estrutura curricular do DEMA](https://dema.ufc.br/wp-content/uploads/2026/02/6-ppc-estrutura-curricular.pdf#page=2) fecham 3.200 h: 2.080 h de disciplinas obrigatórias, 64 h de atividades complementares, 64 h de ações de extensão na UCEE, 256 h de extensão nas disciplinas do GCEE e 736 h de optativas gerais (até 256 h livres). A meta de extensão do GCEE é automática; as 64 h de ações são lançadas à parte. Cada uma das quatro disciplinas necessárias do GCEE soma 64 h ao grupo e 16 h de aula às optativas gerais.

São 33 componentes obrigatórios e 94 optativas no relatório vigente. Para pré-requisitos obrigatórios prevalece o visualizador do SIGAA, que confirma Cálculo Fundamental I antes do II e o requisito de Privacidade de Dados. Os requisitos das optativas seguem a Tabela 6.3 do [PPC integral](https://dema.ufc.br/wp-content/uploads/2024/05/ppc-ciencia-de-dados-dema-cc-ufc.pdf#page=53); códigos provisórios foram conferidos com a lista de oferta da versão atualizada. Três optativas adicionais do SIGAA têm divisão de horas confirmada no cadastro e aviso sobre requisitos não confirmados. As duas de Popularização da Ciência possuem 64 h de extensão, mas a integração ao GCEE não pôde ser confirmada no manual público: só as 16 h teóricas são computadas na simulação. O TCC de 96 h é opcional no PPC, mas não consta no catálogo vigente; o estágio não é obrigatório e pode contar nas atividades complementares quando validado.

### Ciências Biológicas (Bacharelado)

Matriz 2026.2 de Fortaleza, separada da Licenciatura. O [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=788207390&lc=pt_BR) e o [PPC de 2026](https://si3.ufc.br/sigaa/verProducao?key=c3d665267853250081deb05502d34deb&idProducao=3816151#page=38) indicam 3.200 h: 1.696 h de disciplinas obrigatórias (134 h de extensão já contabilizadas), 360 h de estágio, 32 h de TCC, 190 h de atividades complementares, 186 h de UCEE e 736 h de optativas (até 256 h livres). Os três núcleos de formação específica sugerem percursos, sem obrigatoriedade de seguir apenas um nas optativas.

A grade segue o relatório vigente do SIGAA: 31 componentes obrigatórios e 53 optativas. O detalhamento de seis optativas que não aparecem nos quadros do PPC vem do cadastro de cada disciplina; seus requisitos não confirmados são sinalizados. Os quadros e as ementas do PPC informam os requisitos das demais optativas. O código antigo de Cordados em duas ementas foi mapeado à disciplina de mesmo nome da matriz atual. Biologia de Campo mostra a alternativa de Estatística que não pertence ao catálogo. O guia de estágio orienta manter o mesmo núcleo nos dois semestres; não se cria bloqueio formal que o SIGAA não indica.

### Ciências Biológicas (Licenciatura)

Matriz 2026.2 de Fortaleza. O [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=788691810&lc=pt_BR) e o [PPC da Licenciatura](https://si3.ufc.br/sigaa/verProducao?key=c3d665267853250081deb05502d34deb&idProducao=3816151#page=300) somam 3.388 h: 2.512 h de disciplinas (com 144 h de extensão), 400 h de estágio em oito componentes, 32 h de TCC em duas etapas, 80 h de Atividades Complementares I, 40 h de Atividades Complementares II, 196 h na UCEE e 128 h de optativas (até 96 h livres). Os dois requisitos de atividades complementares têm contadores próprios. Plano e progresso ficam separados do bacharelado.

São 51 componentes obrigatórios e 38 optativas no relatório atual. O quadro de optativas, suas ementas e o catálogo registrado fundamentam a divisão de horas e os pré-requisitos; divergências na divisão seguem a ficha atual quando confirmada. O SIGAA exige também Morfologia e Taxonomia de Espermatófitas para Anatomia e Biologia Funcional das Espermatófitas, além de Biologia Celular e Molecular. As fases de estágio e TCC são distribuídas nos semestres indicados, sem acrescentar bloqueios não registrados. Seis optativas presentes apenas no SIGAA mostram aviso quando o pré-requisito não pôde ser confirmado.

### Estatística

Bacharelado de Fortaleza, matriz 2023.1. A [estrutura do DEMA](https://dema.ufc.br/pt/estrutura-curricular-da-estatistica-2023-1/), o [PPC](https://dema.ufc.br/wp-content/uploads/2023/05/ppc-estatistica-2012-atualizado-2022-versao-04nov2022-17h20.pdf#page=45) e o [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?lc=pt_BR&idCurriculo=739078700) indicam 3.008 h: 1.968 h de disciplinas obrigatórias (192 h de extensão já incluídas), 112 h de UCEE, 128 h de atividades complementares, 608 h de optativas (até 224 h livres) e 192 h para concluir Estágio Supervisionado I e II ou Monografia I e II.

O relatório registra 26 obrigatórios e 44 optativos. Quatro desses 44 são as etapas das duas opções de conclusão e aparecem diretamente no 7º e 8º semestres. O progresso curricular usa apenas a opção mais avançada: não mistura uma etapa de cada nem soma duas trilhas completas. A carga concluída mostra o que o aluno realizou, inclusive as duas opções se autorizadas. O fluxograma atual do DEMA e a versão do PPC publicada pelo departamento apontam Análise Multivariada e Planejamento de Experimentos como pré-requisitos da primeira etapa de ambas. O código adicional no PDF do SIGAA não faz parte da matriz atual. A referência a 160 h nas duas atividades iniciais do quadro não bate com o detalhamento e o registro: são 96 h por etapa.

### Física (Bacharelado)

Matriz 2024.1 de Fortaleza, conforme o [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=753871670&lc=pt_BR) e o [PPC, Quadros 2, 3 e 6](https://si3.ufc.br/sigaa/verProducao?key=3c9809618f831789ad810c93a1209e12&idProducao=3081794#page=14). São 3.200 h: 2.240 h de disciplinas, 64 h de monografia, 320 h de ações de extensão na UCEE, 64 h de atividades complementares e 512 h de optativas (até 128 h livres). A grade abre com oito semestres e avisa após 12. A página antiga do departamento não foi usada como matriz atual.

São 32 componentes obrigatórios e 26 optativas. A ficha de Física Estatística sinaliza que o PPC também aponta Física Moderna, enquanto o SIGAA lista apenas Termodinâmica. A monografia exige Mecânica Quântica I e o manual prevê matrícula no último período; não há estágio obrigatório nessa matriz.

### Física (Licenciatura)

Matriz 2026.1 de Fortaleza, distinta do Bacharelado. O [SIGAA](https://www.si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=786210340&lc=pt_BR) e o [PPC atual](https://si3.ufc.br/sigaa/verProducao?idProducao=3795963&key=85da05a35bc7585418f1f0bffad16d31#page=45) fecham 3.310 h: 2.128 h de disciplinas, 400 h de estágios docentes, 64 h de TCC, 195 h de atividades complementares, 331 h de extensão e 192 h de optativas (até 64 h livres). São 40 obrigatórios no relatório, 24 optativas de escolha e a UCEE, que o SIGAA classifica como optativa para registro, mas o PPC exige para integralização.

O contador de extensão soma as ações registradas pelo estudante e 60 h de cada optativa de extensão concluída, até as 331 h. Na simulação, as 4 h teóricas restantes de cada uma entram nas optativas gerais, sem duplicar as horas de extensão. A UCEE é a via principal; quando for necessário recorrer às optativas para completar horas, confirme as regras de matrícula com a coordenação, pois o corpo e o regulamento anexo do PPC divergem sobre o número de disciplinas a cursar. Os cinco correquisitos de laboratórios e a alternativa de Mecânica Teórica I seguem o SIGAA; códigos antigos de pré-requisitos em Eletromagnetismo I e Mecânica Quântica I foram associados às equivalências da matriz atual.

### Geografia (Bacharelado)

Matriz 2023.2 de Fortaleza, conforme o [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=747662090&lc=pt_BR) e o [PPC, Quadros 3–12](https://geografia.ufc.br/wp-content/uploads/2024/07/ppc-geografia-bacharelado-2023.pdf#page=43). São 3.264 h: 2.304 h de disciplinas (incluem 120 h de extensão), 64 h de TCC anual, 208 h de estágio profissional, 96 h de atividades complementares, 208 h de ações na UCEE e 384 h de optativas (até 192 h livres). O TCC aparece uma vez, no semestre em que se inicia. O contador da UCEE registra somente as ações validadas, sem voltar a somar a extensão já integrada às disciplinas.

São 40 componentes obrigatórios e 50 optativas. Três optativas adicionais ao quadro do PPC usam as cargas das fichas atuais do SIGAA e exibem aviso de pré-requisitos não confirmados. Estatística para Geografia e Planejamento Urbano e Regional I usam os códigos atuais do SIGAA, sem duplicar componentes. Estágio e TCC têm orientações dos manuais, sem inventar bloqueios não cadastrados.

## Geografia (Licenciatura)

Matriz 2024.1 de Fortaleza, conforme o [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=757682850&lc=pt_BR) e o [PPC do Departamento de Geografia, Quadros 6–15](https://geografia.ufc.br/wp-content/uploads/2024/02/ppc-geografia-licenciatura-2024.1.pdf#page=52). Das 3.200 h, são 2.192 h de disciplinas obrigatórias (96 h de extensão incluídas), 400 h de estágio, 96 h de TCC, 96 h de atividades complementares, 224 h de ações de extensão e 192 h de optativas (até 128 h livres). O TCC tem dois componentes, no 7º e 8º semestres. O catálogo segue o SIGAA, com aviso quando o PPC não confirma os requisitos da optativa atual.

## Geologia

Matriz 2024.1 de Fortaleza, conferida no [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=754023640&lc=pt_BR) e no [PPC do curso, tabelas 3, 6 e 7](https://geologia.ufc.br/wp-content/uploads/2024/09/02-ppc-geologia-2024-com-anexo-1.pdf). São 4.024 h: 3.328 h de disciplinas obrigatórias (256 h de extensão já inclusas), 112 h de estágio, 112 h de TCC, 64 h de atividades complementares, 152 h de ações de extensão e 256 h de optativas (até 192 h livres). Os correquisitos aparecem separados dos pré-requisitos. Quando o PPC diverge do SIGAA sobre um pré-requisito, a ficha indica a divergência.

## Matemática (Bacharelado)

Matriz 2024.1 de Fortaleza, conferida no [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=755227910&lc=pt_BR) e no [PPC, seção 3.4](https://si3.ufc.br/sigaa/verProducao?idProducao=3546076&key=7ad22b07fa4bc2d54e76fbca70b4f06a#page=29). São 2.774 h: 2.016 h nas disciplinas obrigatórias, 128 h de atividades complementares, 278 h de ações de extensão e 352 h de optativas (até 96 h livres). Não há estágio nem TCC obrigatórios; a monografia opcional validada pode contar 96 h nas atividades complementares.

## Matemática (Licenciatura)

Matriz 2024.1 de Fortaleza, conferida no [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=757340040&lc=pt_BR) e no [PPC, seções 6 e 7](https://si3.ufc.br/sigaa/verProducao?idProducao=3064496&key=28afe99e3284d84930e2e73b4c8ab3a2#page=36). São 3.200 h: 2.240 h em disciplinas obrigatórias, dois estágios de 200 h, 80 h de atividades complementares, 320 h de ações de extensão e 160 h de optativas. A prática como componente curricular já está nas horas das disciplinas e não é somada novamente. Monografia é optativa.

As metas de optativas seguem as áreas detalhadas na seção 6.3: 96 h de Matemática e Ciências e 64 h de Formação Pedagógica. A seção 7.1 inverte os números dos grupos; o planejador usa os nomes das áreas para evitar confusão. Até 64 h podem vir de optativas livres. Nas livres ou nas optativas sem classificação explícita, somente a parcela atribuída à área pela coordenação deve ser informada, sem contar a mesma hora em dois grupos.

## Química (Bacharelado)

Matriz 2024.1 de Fortaleza. As duas entradas atuais no [SIGAA](https://si3.ufc.br/sigaa/public/curso/curriculo.jsf?id=657437&lc=pt_BR) têm as mesmas disciplinas e cargas, então aparecem em uma só grade. O [PPC, tabelas 5–7](https://si3.ufc.br/sigaa/verProducao?idProducao=3047320&key=2ec82b791b16de6545fddb14c65aa429#page=44), e as fichas do SIGAA fundamentam as 3.236 h: 2.432 h em disciplinas obrigatórias, 160 h de estágio, 32 h de atividades complementares, 324 h de ações de extensão e 288 h de optativas (até 128 h livres). A monografia é defendida como parte do estágio, sem horas de TCC separadas.

## Química (Licenciatura)

Grade de Fortaleza em vigor antes de 2027.1, conferida no [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=753275790&lc=pt_BR) e no [PPC, seção 3.1](https://si3.ufc.br/sigaa/verProducao?idProducao=2972009&key=2c18fda697625273a38519e0f4ce2d2a#page=31). São 3.200 h: 2.272 h de disciplinas obrigatórias, 400 h de estágio, 32 h de TCC, 80 h de atividades complementares, 320 h de ações de extensão e 96 h de optativas (até 96 h livres dentro dessa meta). As práticas de ensino não são somadas duas vezes. Para o mínimo de optativas, prevalecem as 96 h que constam do SIGAA e da Tabela 3.1 do PPC; o texto após a Tabela 3.6 menciona 128 h. O SIGAA também lista uma [estrutura distinta com início em 2027.1](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=798703810&lc=pt_BR); seu conteúdo não foi misturado a esta grade.

## Agronomia

Fortaleza, estrutura 2024.2 do [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=760226670&lc=pt_BR), conferida com o [PPC da coordenação](https://agronomia.ufc.br/wp-content/uploads/2024/09/ppc-2023vf.pdf#page=186). São 4.480 horas-aula de 50 minutos, equivalentes a 3.733 h 20 min de 60 minutos. A carga inclui 3.328 h de disciplinas obrigatórias, 256 h de estágio, 64 h de TCC, 64 h de atividades complementares, 112 h de ações de extensão e 656 h optativas (até 80 h livres já incluídas). O mínimo de optativas segue o SIGAA e o Quadro 02 do PPC, que fecham a carga total; o texto da seção 15.2 menciona 672 h. As 336 h de extensão nas obrigatórias já fazem parte das disciplinas; somadas às 112 h de ações, são 448 h de extensão na matriz. A modalidade de estágio concentrado não soma horas às três etapas do percurso regular. Nos pré-requisitos das obrigatórias, a grade segue o SIGAA; Agrometeorologia tem aviso porque o PPC também cita Elementos de Física II.

## Economia Ecológica

Fortaleza, estrutura 2026.1 do [SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=781854570&lc=pt_BR), conferida com o PPC 2025 [publicado pela coordenação](https://economiaecologica.ufc.br/pt/documentos-e-formularios/). São 3.200 h: 1.936 h de disciplinas obrigatórias (incluem 128 h de Projeto de Pesquisa e 160 h de extensão nos cinco Trabalhos de Campo Integrados), 80 h de TCC, 192 h de atividades complementares, 160 h de ações de extensão e 832 h de optativas (até 512 h livres dentro dessa meta). O estágio não é obrigatório nessa estrutura. Os trabalhos de campo seguem a sequência I a V do PPC; o visualizador do SIGAA ainda cita os códigos da grade anterior nos pré-requisitos. O catálogo usa as optativas do relatório da estrutura atual, inclusive Educação Ambiental com 32 h; duas optativas citadas no Quadro 7 do PPC não constam desse relatório.

## Engenharia de Pesca

A [matriz 2025.2 de Fortaleza no SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=776010080&lc=pt_BR) totaliza 3.600 h: 2.560 h de disciplinas obrigatórias, 240 h de estágio, 64 h de TCC, 136 h de atividades complementares, 360 h de ações de extensão e 240 h de optativas (até 96 h livres, dentro das 240 h). A disciplina Extensão Pesqueira está nas obrigatórias e não desconta das 360 h. [PPC, Quadro 5 e § 3.4](https://si3.ufc.br/sigaa/verProducao?idProducao=3595749&key=d1e52306d47bf08dd9985e58a9d5fee6#page=40). Pré-requisitos obrigatórios seguem a matriz no SIGAA; em Topografia Aplicada à Aquicultura, o PPC diverge ao listar Cálculo Fundamental I. Os pré-requisitos das optativas seguem o PPC. A divisão entre aula, prática e EaD usa as fichas públicas do SIGAA quando verificadas e a tabela do PPC nos demais casos.

## Zootecnia

A [estrutura 2025.1 de Fortaleza no SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=767414541&lc=pt_BR) tem 3.616 h: 2.480 h de disciplinas obrigatórias, 240 h de estágio (quatro de 60 h do 7º ao 10º), 32 h de TCC, 90 h de atividades complementares, 362 h de ações de extensão e 412 h de optativas (até 160 h livres). Registre apenas ações de extensão validadas, sem contar também como atividades complementares. A [norma de extensão](https://cursodezootecnia.ufc.br/wp-content/uploads/2025/03/normas-extensao.pdf) pede 80% em ciências agrárias e permite até 20% de livre escolha.

O catálogo usa as optativas do SIGAA e os pré-requisitos do [PPC](https://cursodezootecnia.ufc.br/wp-content/uploads/2025/03/ppc-zootecnia-2025.pdf#page=39), com as equivalências para Fundamentos de Economia Rural I e Avicultura. Para Toxicologia Aplicada à Produção Animal, a ficha do SIGAA confirma 32 h de aula e 16 h de prática. O catálogo oficial não lista Diferença e Enfrentamento Profissional nas Desigualdades Sociais, mencionada no PPC.

## Biblioteconomia

A [estrutura de Fortaleza no SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=729129600&lc=pt_BR) é rotulada 2022.1, mas corresponde ao [PPC para ingressantes a partir de 2023.1](https://biblioteconomia.ufc.br/pt/sobre-o-curso/ppc/). São 3.200 h: 2.304 h de disciplinas obrigatórias (incluem 216 h de extensão), 288 h de estágio, 96 h de TCC, 96 h de atividades complementares, 104 h de ações de extensão e 312 h de optativas (até 128 h livres). As horas da optativa Bibliometria estão dentro de sua carga total e não abatem automaticamente as 104 h de ações.

O SIGAA pede os componentes dos sete primeiros semestres antes de Atuação e Ética Profissional, Estágio e TCC II. Ética é correquisito de Estágio e TCC II. Para TCC I e Estudo de Comunidades, Metodologia da Pesquisa é a opção presente nesta matriz; a alternativa com código antigo se aplica à transição de currículos. A exigência de terminar o restante da grade para agendar a banca está no [Manual de TCC](https://biblioteconomia.ufc.br/wp-content/uploads/2023/11/manual-de-tcc-do-curso-de-biblioteconomia-vigente-a-partir-de-2023.1.pdf) e não é tratada como um bloqueio de matrícula.

## Ciências Sociais (Bacharelado)

A [estrutura integral de Fortaleza no SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=754114430&lc=pt_BR) e o [PPC, pp. 38–49](https://si3.ufc.br/sigaa/verProducao?idProducao=3002234&key=dadd1ab5e6b212263f758a073a6d9070#page=38) somam 2.640 h: 1.360 h de disciplinas e módulo, 192 h de pesquisa orientada, 160 h de TCC, 264 h de ações de extensão, 88 h complementares e 576 h de optativas. Entre as optativas, são necessários 256 h nas unidades de Antropologia, Ciência Política e Sociologia e 128 h nos Componentes Específicos. As horas excedentes desses grupos podem preencher a parte geral, não substituir o outro grupo. As optativas livres têm limite de 192 h, dentro das 576 h.

A lista de optativas segue o PPC; Antropologia Brasileira ficou de fora enquanto a equivalência também indicada para Antropologia IV não for esclarecida. Confirme no SIGAA a oferta e os requisitos atuais de matrícula. O Estágio Profissional Supervisionado é optativo; não se confunde com Pesquisa Orientada I e II, que são obrigatórias. As matrizes vespertino/noturno e integral têm graus diferentes e não devem ser misturadas.

## Ciências Sociais (Licenciatura)

A [estrutura vespertino/noturno de Fortaleza no SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=753434240&lc=pt_BR) e o [PPC, pp. 41–53](https://si3.ufc.br/sigaa/verProducao?idProducao=2971977&key=92dcd5edebb236c1c7ad4a897cf93a17#page=41) somam 3.200 h: 1.728 h de disciplinas, 16 h de oficina, 400 h em três estágios de docência, 160 h de TCC, 128 h complementares, 320 h de ações de extensão e 448 h de optativas. São obrigatórias 128 h de Componentes Específicos; 192 h nas áreas do curso são recomendadas e até 128 h podem ser de optativas livres.

As horas de Prática como Componente Curricular (PCC) já integram a carga dos componentes; não são somadas novamente. Antropologia Urbana consta no SIGAA com 64 h de aula confirmadas na ficha do componente, embora não apareça na tabela de integralização do PPC. Antropologia Brasileira consta como optativa distinta no SIGAA; se usar a equivalência antiga mencionada no PPC também para Antropologia IV, confirme o aproveitamento sem duplicar a disciplina.

## História (Licenciatura)

A [estrutura 2026.1 de Fortaleza no SIGAA](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=784887490&lc=pt_BR) soma 3.200 h: 2.176 h de disciplinas, 400 h em cinco estágios, 96 h em dois TCCs, 144 h de atividades complementares, 64 h de ações de extensão e 320 h de optativas (até 128 h livres, conforme o PPC). As 256 h de extensão nas disciplinas são parte das 2.176 h e não entram no contador de ações.

O [PPC publicado pela UFC](https://historia.ufc.br/wp-content/uploads/2025/05/ppc-dh-ufc.pdf#page=19) descreve quatro estágios e um TCC, como na estrutura 2024.1. Para etapas, cargas e pré-requisitos, o planejador segue o visualizador e o relatório da 2026.1; para a subdivisão das disciplinas que não mudaram, usa o PPC e fichas oficiais. História da África Contemporânea e História e Patrimônio Cultural constam no relatório com 64 h, sem uma subdivisão confirmada. Para Campo – História do Brasil I, o PPC indica a disciplina anterior equivalente a História do Brasil Colônia; confira a regra de matrícula da 2026.1 no SIGAA.

## Letras – Português (Licenciatura)

O [relatório SIGAA 2024.1 publicado pela coordenação](https://letrasdiurno.ufc.br/wp-content/uploads/2024/10/estrutura-curricular-lingua-portuguesa.pdf) e o [PPC](https://letrasdiurno.ufc.br/wp-content/uploads/2024/10/ppc-lingua-portuguesa.pdf#page=40) confirmam 3.200 h: 2.016 h de disciplinas, 416 h em cinco estágios, 100 h de atividades complementares, 188 h de ações de extensão e 480 h de optativas. Até 128 h de optativas livres contam dentro das 480 h. O curso não exige TCC.

As 136 h de extensão das disciplinas obrigatórias já fazem parte das 2.016 h. A carga extensionista indicada em algumas optativas aparece no detalhe, mas não é abatida automaticamente das 188 h de ações. O catálogo e os pré-requisitos seguem o relatório 2024.1 da habilitação única, não o currículo antigo da página genérica de Letras. Para Seminários de Pesquisa Aplicada ao Ensino de Literatura Vernácula, foi usado o registro de 32 h do relatório, no 7º semestre.

## Letras – Espanhol (Licenciatura noturna)

A [estrutura 2020.1 de Fortaleza](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=706582730&lc=pt_BR) e o relatório atual no SIGAA somam 3.228 h: 1.760 h de disciplinas, 128 h de Estudos Orientados, 400 h em seis estágios, 96 h de TCC, 200 h complementares, 324 h de ações de extensão e 320 h de optativas. As optativas livres têm limite de 320 h, incluídas nesse total. O [PPC publicado pela coordenação](https://letrasespanholnoturno.ufc.br/wp-content/uploads/2025/06/ppc-atualizado-2022.pdf#page=61) indica 384 h de optativas em uma distribuição diferente; usamos a carga do relatório atual, que fecha as 3.228 h com os componentes obrigatórios vigentes.

Registre as ações validadas nas 324 h de extensão, sem repetir em Atividades Complementares. Os estágios exigem Didática do Ensino da Língua Espanhola II. O TCC e os Seminários de Pesquisa Aplicada exigem Estudos Orientados II. Esta é a licenciatura de habilitação única, não a grade de Português e Espanhol.

## Letras – Inglês (Licenciatura noturna)

A [estrutura 2024.1 de Fortaleza](https://si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=756931030&lc=pt_BR) e o relatório público do SIGAA indicam 3.208 h: 1.920 h de disciplinas, 400 h em quatro estágios, 200 h de atividades complementares, 112 h de ações de extensão e 576 h de optativas. Essas 576 h podem ser cumpridas em optativas livres. Não há TCC nesta matriz; a coordenação reserva [as orientações de TCC](https://letrasinglesnoturno.ufc.br/pt/trabalho-de-conclusao-de-curso/) ao currículo 2010.1A.

As 208 h de extensão dentro de disciplinas obrigatórias não são registradas novamente nas 112 h de ações. A optativa Fundamentos Práticos do Ensino da Língua Inglesa tem extensão em sua carga, sem abatimento automático das ações. Análise de Textos Literários em Língua Inglesa foi cadastrada com as 32 h do relatório atual, não as 64 h indicadas na página de programas. A licenciatura noturna não é a habilitação Português e Inglês.

## Secretariado Executivo (Noturno)

A [estrutura 2025.1 de Fortaleza no SIGAA](https://www.si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=762778830&lc=pt_BR) e o [PPC (Quadros V e VII)](https://www.si3.ufc.br/sigaa/verProducao?idProducao=3180365&key=cae331c64602ba170b814fe182eafdbd#page=72) confirmam 2.432 h: 1.600 h de disciplinas obrigatórias, 80 h de estágio, 128 h de monografia, 60 h de atividades complementares, 244 h de ações de extensão e 320 h de optativas (até 128 h livres).

O estágio está no 6º semestre no SIGAA e exige Fundamentos da Administração e Gestão Secretarial. A monografia exige Metodologia do Trabalho Científico I e II. Nas 52 optativas, a divisão da carga segue o PPC, exceto quando a ficha pública do componente informa uma divisão diferente, como nas oficinas, em Língua Espanhola para Fins Específicos II e na optativa a distância Diferença e Enfrentamento Profissional nas Desigualdades Sociais. Espanhol II exige Espanhol I; requisitos de oficinas que só constam na matriz de Jornalismo não foram transferidos.

## Medicina (Fortaleza)

A [matriz 2024.2 do SIGAA](https://www.si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=759377790&lc=pt_BR) e o [PPC vigente da FAMED](https://www.medicina.ufc.br/wp-content/uploads/2026/02/PPC_2024.2_Com_modificacao_apos_revisao-1_compressed.pdf#page=56) indicam 8.296 h: 4.116 h de módulos entre o 1º e o 8º (incluindo 642 h de extensão), 3.680 h de internato, 160 h de extensão rural no CRUTAC, 30 h de ações de extensão de livre escolha, 110 h de atividades complementares e 200 h de optativas (até 60 h livres). Não há TCC obrigatório.

O SIGAA junta internato e optativas no mínimo de 3.880 h. No planejador, uma opção por área do internato conta, com a carga reduzida nos dois rodízios em que houver recesso e sem contar o CRUTAC duas vezes. A trilha deve seguir o que foi definido pela coordenação. O regimento anexado ao PPC menciona 240 h optativas antes do internato; a divergência com as 200 h da matriz é exibida sem criar um bloqueio não confirmado. O total de cada disciplina segue o SIGAA; o detalhamento segue as linhas individuais do PPC, não a linha de subtotal divergente. Quando a divisão não é confirmada, aparece apenas a carga total da optativa.

## Fisioterapia (Fortaleza)

A [matriz 2025.1 do SIGAA](https://www.si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=769237660&lc=pt_BR) e o [PPC do curso (Figuras 9 a 11)](https://fisioterapia.ufc.br/wp-content/uploads/2025/03/ppc-curso-de-fisioterapia-2022-para-cadastro-sigaa-25.11.pdf#page=61) confirmam 4.357 h: 2.768 h de disciplinas (64 h de extensão incluídas), 896 h de estágio, 96 h de TCC, 96 h de atividades complementares, 373 h de UCEE e 128 h de optativas (até 64 h livres).

O estágio tem um só cartão de 896 h, sem duplicar as horas do 9º e do 10º semestre, e mantém os 12 pré-requisitos cadastrados. Seu [regimento](https://www.si3.ufc.br/sigaa/verProducao?idProducao=3364285&key=5fa271b2db5bfdb32ff32e77f7a11e05#page=210) orienta também concluir todos os módulos até o 8º. TCC II e III exigem TCC I. As 21 optativas do relatório incluem dois componentes de Cosmetologia: as fichas públicas detalham cargas distintas, sem confirmar equivalência na matriz.

## Farmácia (Fortaleza)

A [matriz 2025.1 do SIGAA](https://www.si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=762326450&lc=pt_BR) e o [PPC da UFC](https://www.si3.ufc.br/sigaa/verProducao?idProducao=3168939&key=e7a8f0fc080e8b49bb837ff628e94ebb#page=40) confirmam 5.200 h: 3.504 h de disciplinas obrigatórias, 624 h de estágios intermediários, 416 h de Estágio Diferenciado, 16 h de monografia, 56 h de atividades complementares, 520 h de UCEE e 64 h de optativas gerais (até 32 h livres).

Embora o SIGAA reúna 480 h na categoria de optativas, apenas uma das seis modalidades de Estágio Diferenciado conta e não substitui optativas gerais. O estágio fica no 10º semestre e o PPC exige os seis estágios intermediários além das disciplinas teóricas e teórico-práticas. Os correquisitos seguem o cadastro atual, incluindo os módulos de Produção e Controle de Qualidade. Para Avaliação de Tecnologias em Saúde, o equivalente de Gestão Farmacêutica da matriz antiga não é presumido. Em Diferença e Enfrentamento Profissional nas Desigualdades Sociais, as 64 h são de EaD conforme a ficha SIGAA do componente.

## Odontologia (Fortaleza)

A [matriz 2024.1 do SIGAA](https://www.si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=754066540&lc=pt_BR) e os Quadros 1 e 5 do [PPC vigente](https://www.si3.ufc.br/sigaa/verProducao?idProducao=2995870&key=2df5e5bd12000bb813b2e57efb673017#page=21) indicam 4.326 h: 3.136 h de disciplinas, 864 h de estágios (incluindo 160 h do CRUTAC), 32 h de TCC em duas etapas, 88 h de atividades complementares, 142 h de UCEE e 64 h de optativas. As 294 h de extensão dentro das disciplinas não são lançadas novamente na UCEE. O apêndice menciona 228 h em uma passagem, mas a grade vigente e a seção 9.2 confirmam 142 h.

Os estágios e TCCs seguem os requisitos cadastrados na matriz vigente. As 19 optativas seguem o catálogo do SIGAA (não foi confirmado um limite de optativas livres); os requisitos identificados no PPC ficam visíveis antes de adicionar à grade.

## Enfermagem (Fortaleza)

- Matriz 2025.1: 4.480 h em 10 semestres previstos, até 15. São 2.976 h de disciplinas dos semestres 1–8, 896 h em dois internatos, 256 h em Práticas Interprofissionais em Atenção Hospitalar e CRUTAC, 64 h de monografia, 128 h de atividades complementares, 32 h de UCEE e 128 h de optativas (até 96 h livres).
- Das 458 h de extensão, 426 h já estão nos componentes obrigatórios. O contador de UCEE registra as 32 h restantes. As 128 h de atividades complementares são exigidas para o Internato II conforme o manual.
- [Estrutura SIGAA](https://www.si3.ufc.br/sigaa/public/curso/curriculo.jsf?id=657454&lc=pt_BR) e [PPC, Tabelas 3, 5 e 6](https://www.si3.ufc.br/sigaa/verProducao?idProducao=3448355&key=07daefd3a40d24cccc1ceea0cbf52b3b#page=59). Usamos a relação vigente de 32 optativas do SIGAA. Os cartões registram as divergências de pré-requisitos entre o SIGAA e a tabela do PPC.

## Ciências Ambientais (Fortaleza)

- Matriz 2025.1: 3.200 h em 8 semestres previstos, até 12. São 2.144 h de disciplinas obrigatórias (48 h de extensão), 192 h de estágio, 128 h de TCC em duas etapas, 112 h de atividades complementares, 272 h de UCEE e 352 h de optativas (até 128 h livres).
- A carga de optativas segue o SIGAA e a Tabela 3 do PPC, não as 320 h citadas numa nota de rodapé. Oferta de optativas segue os 42 componentes no SIGAA; Relações Étnico-Raciais e Africanidades aparece no PPC, mas não nesse catálogo. O TCC II exige o TCC I conforme a seção 4.6 do PPC.
- [Estrutura SIGAA](https://www.si3.ufc.br/sigaa/public/curso/curriculo.jsf?id=657503&lc=pt_BR) e [PPC do Labomar](https://labomar.ufc.br/wp-content/uploads/2025/11/ppc-ciencias-ambientais-2025.1.pdf#page=15).

## Oceanografia (Fortaleza)

- Matriz 2025.1: 3.200 h em 8 semestres previstos, até 12. São 2.192 h de disciplinas obrigatórias, 128 h de TCC (32 + 96), 116 h de atividades complementares, 100 h de embarque supervisionado, 184 h de UCEE e 480 h de optativas (até 80 h livres).
- As 136 h de extensão das obrigatórias não são somadas de novo no contador de UCEE. O estágio curricular de 64 h é optativo, distinto do embarque obrigatório.
- [SIGAA](https://www.si3.ufc.br/sigaa/public/curso/curriculo.jsf?id=657497&lc=pt_BR) e [PPC do Labomar](https://labomar.ufc.br/wp-content/uploads/2025/09/ppc-25-1-oceano-equivalenciasincluidas.pdf#page=17). O relatório e as fichas da matriz vigente prevalecem nas divergências de códigos e cargas; Tópicos Especiais IV tem duas opções distintas (32 h e 64 h).

## Direito (Diurno, Fortaleza)

- Matriz 2007.1 publicada no SIGAA: 3.712 h, com 10 semestres previstos e até 15. São 2.624 h de disciplinas obrigatórias, 320 h de prática jurídica (160 + 160), 32 h de defesa de monografia, 320 h de atividades complementares e 416 h de optativas.
- A grade segue as cargas e o catálogo públicos do SIGAA. O projeto pedagógico anterior listava 544 h de optativas; a página da Faculdade ainda informa 96 h em cada estágio, enquanto as fichas atuais confirmam 160 h. Não foi incluída UCEE sem registro nessa matriz. O noturno tem as mesmas obrigatórias, mas dois componentes a menos no catálogo.
- [Estrutura no SIGAA](https://www.si3.ufc.br/sigaa/public/curso/curriculo.jsf?id=657444&lc=pt_BR), [estrutura na Faculdade](https://fadir.ufc.br/pt/graduacao/estrutura-curricular/) e [PPC](https://fadir.ufc.br/wp-content/uploads/2017/10/ppp-direito-ufc-2012.pdf#page=23).

## Direito (Noturno, Fortaleza)

- [Matriz noturna 2007.1 no SIGAA](https://www.si3.ufc.br/sigaa/public/curso/curriculo.jsf?id=657443&lc=pt_BR): as mesmas obrigatórias e 3.712 h do diurno, com 50 optativas no catálogo em vez de 52. São 416 h de optativas para integralizar. Os planos dos dois turnos são guardados separadamente.

## Pedagogia (Diurno, Fortaleza)

- [Matriz de 2026.2 no SIGAA](https://www.si3.ufc.br/sigaa/public/curso/curriculo.jsf?id=657468&lc=pt_BR) e [PPC, seção 7.2 e apêndices A/B](https://www.si3.ufc.br/sigaa/verProducao?idProducao=4074333&key=f2f39306a6880c7f97b8822f4dfd4018#page=65). São 3.200 h em 8 semestres previstos: 1.840 h obrigatórias, 400 h nos sete estágios, 64 h de TCC anual, 64 h de atividades complementares, 320 h de extensão e 512 h de optativas.
- O catálogo tem 63 optativas. O PPC distribui a oferta em quatro eixos de aprofundamento, sem mínimo publicado por eixo. O contador de extensão inclui UCEE e ACCS validadas, sem duplicar estágio, TCC ou atividades complementares. O Estágio Integrador VII exige os cinco componentes de ensino.

## Pedagogia (Noturno, Fortaleza)

- [Matriz de 2026.2 no SIGAA](https://www.si3.ufc.br/sigaa/public/curso/curriculo.jsf?id=657469&lc=pt_BR) e [PPC do Noturno](https://www.si3.ufc.br/sigaa/verProducao?idProducao=4019782&key=4cc3c480327f9064062919f4b24415b4#page=103). São 3.200 h em 10 semestres previstos, até 15: 1.840 h obrigatórias, 400 h nos sete estágios, 64 h de TCC anual a partir do 9º, 64 h de atividades complementares, 320 h de extensão e 512 h de optativas (até 192 h livres).
- O catálogo do turno reúne 65 optativas. O PPC confirma equivalências para os códigos anteriores de Educação Infantil e Pesquisa Educacional I. O planejador segue os requisitos cadastrados; os cartões de estágios V e VI avisam sobre as exigências adicionais citadas no manual.

## Educação Física (ABI, Fortaleza)

- [Etapa comum de 2025.1 no SIGAA](https://www.si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=769432750&lc=pt_BR), [PPC compartilhado](https://si3.ufc.br/sigaa/verProducao?idProducao=3968048&key=a6202d9eafbb8de4b19a6dc234796f23#page=43). São 1.696 h em 32 componentes obrigatórios, distribuídos em 4 semestres. Não há optativas, UCEE ou atividades complementares separadas na matriz da etapa comum.
- ABI é o ingresso comum, não uma titulação. A escolha entre Bacharelado e Licenciatura é feita a partir do 4º semestre, após cursar 1.280 h de componentes da etapa comum, sem contar extensão nem atividades complementares.

## Sistemas e Mídias Digitais (Diurno, Fortaleza)

- [Matriz de 2025.1](https://smd.ufc.br/wp-content/uploads/2025/10/matriz-smd-diurno-2025-1.pdf) e [PPC, seção 3.4](https://si3.ufc.br/sigaa/verProducao?idProducao=3450118&key=2b98286a810a184a7c65c7e2c0b861fc#page=46): 2.880 h em 8 semestres previstos, até 12. São 1.344 h de disciplinas obrigatórias, 128 h de TCC, 128 h de atividades complementares, 64 h de UCEE e 1.216 h de optativas/eletivas.
- As 1.216 h incluem 4 eletivas do 4º semestre (256 h), 3 do 5º (192 h), 3 do grupo especial de extensão (192 h) e 576 h gerais. Excedentes dos grupos só contam uma vez, nas gerais. O PPC e a matriz apontam até 256 h livres, apesar das 128 h citadas pelo guia geral.
- Das 288 h de extensão, 176 h já estão nas obrigatórias, 48 h vêm das três disciplinas do grupo especial e 64 h são registradas na UCEE. O catálogo inclui os componentes que o relatório público do SIGAA acrescentou ao PDF.

## Sistemas e Mídias Digitais (Noturno, Fortaleza)

- A [matriz noturna 2025.1](https://smd.ufc.br/wp-content/uploads/2025/10/matriz-smd-noturno-2025-1.pdf) tem 2.880 h em 9 semestres previstos, até 14. Projeto de Trabalho Final é do 8º semestre, e TCC do 9º. Os planos e o progresso dos turnos ficam separados.
- Os dois turnos têm as mesmas 62 optativas cadastradas e os mesmos grupos: 4 eletivas do 4º, 3 do 5º, 3 do grupo especial de extensão, mais 576 h gerais (até 256 h livres). As horas de extensão dentro das disciplinas não são relançadas na UCEE.

## Dança (Licenciatura, Fortaleza)

- A [matriz 2026.2 do SIGAA](https://www.si3.ufc.br/sigaa/public/curriculo/embed/view.jsf?idCurriculo=790743120&lc=pt_BR) soma 3.200 h em 8 semestres previstos, até 12. São 1.504 h de disciplinas obrigatórias, 400 h em oito estágios de 50 h, 256 h de pré-projeto e projeto experimental, 112 h de atividades complementares, 224 h de UCEE e 704 h de optativas.
- As 96 h de extensão dentro das obrigatórias não são lançadas novamente na UCEE. O [PPC anterior](https://si3.ufc.br/sigaa/verProducao?idProducao=3173104&key=9b8fcbe3d959e85a64704afdf5130c2e#page=78) ajuda a conferir subcargas de componentes mantidos. A carga optativa mínima e os estágios seguem a matriz atual; limite de livres e pré-requisitos das optativas não foram presumidos.
