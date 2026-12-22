# DESIGN.md — Grade Interativa UFC

## Leitura
Site para estudantes da UFC acharem o curso e planejarem semestres, no computador e no celular, em HTML, CSS e JavaScript sem dependências.

| Página | Intenção | Variação | Movimento | Densidade |
|---|---|---|---|---|
| Início | achar o curso | média | baixo | média |
| Grade | operar o plano | baixa | baixo | alta |

Sucesso: no início, achar o curso sem rolar por capas; na grade, ver de relance o que já dá para cursar.

## Direção: guia do estudante
- A Reitoria identifica a UFC no topo. O título, uma frase e a busca vêm antes dela no celular.
- Os cursos são um índice por área. A capa ilustrada aparece no curso fixado, no cursor e na visualização em grade.
- As áreas só facilitam a busca; não representam centros ou institutos da UFC. Curso novo sem área cai em "Outros": cadastre-o em `areas`, em `js/courses.js`.
- Na grade, liberada tem fundo branco e contorno na cor do curso; bloqueada fica sem fundo, com cadeado; concluída fica verde, com check. O estado nunca depende só da cor.

## Tokens
```design-tokens
fonts: Bricolage, Manrope
colors: #f5c6b8, #1d2452, #172036, #55627a, #f3f5f8, #d9e0e8, #22a974, #d3f0e1
radii: 2px, 3px, 4px, 6px, 10px
```
- `--rosa` e `--rosa-ink`: fachada da Reitoria; só na página inicial.
- `--ui-*`, `--paper`, `--line`: paleta do curso, em `css/themes.css`. `--cover` é o fundo da capa.
- `--radius` (6px) em controles e cartões; `--radius-surface` (10px) só em ficha e diálogo.
- Sombra só no que flutua: ficha, ajuda, diálogo e cartão sendo arrastado.

## Não faça
- Listra lateral colorida, etiqueta em formato de pílula, vidro fosco, fundo quadriculado, cartão que levanta no hover.
- Repetir "disponível" e "bloqueada" como texto visível em cada cartão. O texto continua para leitores de tela.
- Gradiente decorativo. O único permitido escurece a arte atrás do título das capas.

## Decisões
### 2026-12-21 — Índice no lugar das capas
- Porquê: 74 capas escuras davam cerca de 6.000 px de rolagem e o mesmo peso a todos os cursos.
- As capas continuam disponíveis em "Ver em grade".
### 2026-12-21 — Progresso no cartão do curso
- A grade grava `ufcPlanner:progress:<curso>` ao renderizar; o início só lê. Sem esse resumo, o cartão mostra apenas semestres e horas.
