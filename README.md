# Desafios da modernização de sistemas legados com agentes de IA no desenvolvimento de software

**Autora:** Anna Beatriz Resende Oki Corrêa

## Resumo

Sistemas legados guardam regras de negócio importantes, mas usam tecnologias antigas e são caros de manter. Agentes de IA para o desenvolvimento podem ajudar a modernizá-los, mas os estudos mostram limites: o desempenho cai em projetos grandes e parte das regras do sistema pode deixar de ser migrada. Este trabalho busca responder quais são os desafios para converter e atualizar sistemas legados para novas tecnologias por meio de agentes de IA, do ponto de vista do desenvolvimento.

O estudo de caso usa um sistema real, feito em Power Apps. Quatro regras de negócio, escritas em Power Fx, foram convertidas para Python por um agente de IA, em duas conversões. Os dados são sintéticos.

## Situação atual

O texto do TCC está concluído. O PDF está em `TCC.pdf`.

## Onde está cada coisa

| Arquivo ou pasta | O que tem |
|------------------|-----------|
| `TCC.tex` | Versão atual do TCC: arquivo principal, que junta todos os capítulos. |
| `capitulos/cap1_introducao.tex` | Introdução: contexto, problema, justificativa, pergunta de pesquisa e organização do trabalho. |
| `capitulos/objetivos.tex` | Objetivo geral e objetivos específicos. |
| `capitulos/cap2_*.tex` | Fundamentação teórica: sistemas legados, agentes de IA, verificação e desafios. |
| `capitulos/proposta.tex` | Metodologia (Capítulo 4): estudo de caso, escolha do sistema, dados sintéticos, resultados esperados, uso do agente de IA, avaliação e aspectos éticos. |
| `capitulos/descricao_sistema.tex` | Seção 4.3, "O sistema legado", incluída na metodologia. |
| `capitulos/resultados.tex` | Resultados e discussão (Capítulo 5): conversão das regras, comparação, desafios observados e limitações. |
| `capitulos/consideracoes_finais.tex` | Conclusão. |
| `capitulos/apendice.tex` | Apêndices A a E: fórmula no editor do Power Apps, execução dos testes, comparação com os resultados esperados, pedido feito ao agente e arquivo de dúvidas. |
| `capitulos/anexo.tex` | Modelo de anexo do gabarito, sem conteúdo do trabalho. Não é incluído em `TCC.tex`. |
| `TCC.bib` | Referências bibliográficas (BibTeX). |
| `figuras/` | Figuras usadas no texto: telas do sistema, fórmula e saída dos testes. |
| `images/` | Logotipo da capa (`logo.png`). O `logop.png` não é usado no texto. |
| `estudo-caso/` | Material do estudo de caso: fórmulas em Power Fx, dados sintéticos, roteiro de teste no Power Apps, resultados esperados, código da primeira conversão (`python/`) e o registro dela (`registro_conversao.md`). |
| `estudo-caso/conversao_v2/` | Segunda conversão, feita pelo agente em pasta isolada: cópias das fórmulas e dos dados, pedido (`PEDIDO.md`, Apêndice D), código (`regras.py`), testes (`test_regras.py`) e arquivo de dúvidas (`DUVIDAS.md`, Apêndice E). |
| `estudo-caso/comparacao_v2/` | Script (`compara_v2.py`) e saída (`saida.txt`) da comparação da segunda conversão com os resultados esperados (Apêndice C). |
| `prototipo/` | Três exemplos de fórmulas no estilo de planilha (`exemplos.txt`). Não são usados no texto. |
| `sty/` | Pacotes e estilos (`.sty`) auxiliares. |

## Como compilar

O texto é escrito em LaTeX, com a classe [abntex2](https://www.abntex.net.br/).

**Pré-requisitos:** uma distribuição LaTeX (MiKTeX ou TeX Live), Perl e `latexmk`.

Pelo terminal, na raiz do projeto:

```
latexmk -pdf TCC.tex
```

Ou, no VS Code, com a extensão **LaTeX Workshop**: abra `TCC.tex` e compile pelo botão *Build LaTeX project* (ou salve o arquivo, se a compilação automática estiver ativa).

O PDF gerado é `TCC.pdf`, que fica versionado. Os demais arquivos de compilação (`.aux`, `.log`, `.bbl` etc.) são ignorados pelo git.

## Trabalhando em mais de uma máquina

1. Ao começar: `git pull`
2. Ao terminar:
   ```
   git add .
   git commit -m "descrição do que mudou"
   git push
   ```

## Aviso

Este repositório é privado e deve continuar assim, por conter fórmulas de um sistema de instituição pública.
