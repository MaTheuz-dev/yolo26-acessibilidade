# Dataset de Detecção de Elementos de Acessibilidade

## 1. Visão Geral

Este conjunto de dados foi desenvolvido para apoiar pesquisas em visão computacional e detecção de elementos relacionados à acessibilidade em ambientes públicos e urbanos. O dataset contém imagens que representam diferentes elementos de acessibilidade, anotadas manualmente com bounding boxes para tarefas de detecção de objetos. Sua composição foi realizada a partir de imagens selecionadas de datasets e repositórios de dados publicamente disponíveis. As anotações originais das fontes consultadas não foram reutilizadas. Todas as anotações presentes neste projeto foram criadas de forma independente, utilizando a ferramenta de anotação MakeSense.

## 2. Classes de Objetos

O projeto define 13 classes de objetos relacionadas à acessibilidade em ambientes públicos e urbanos. Cada classe possui um identificador numérico (*ID*), utilizado pelo formato de anotação YOLO.

A tabela abaixo apresenta todas as classes, preservando a identificação e a ordem estabelecidas no arquivo `data.yaml`.

| ID | Nome da classe |
|---:|---|
| 0 | `rampa_acesso` |
| 1 | `corrimao` |
| 2 | `vaga_acessivel` |
| 3 | `elevador` |
| 4 | `porta_automatica` |
| 5 | `rebaixamento_calcada` |
| 6 | `escada` |
| 7 | `banheiro_acessivel` |
| 8 | `piso_tatil` |
| 9 | `sinalizacao_braille` |
| 10 | `sinalizacao_sonora` |
| 11 | `simbolo_acessibilidade` |
| 12 | `pictograma_orientacao` |


Observação: a definição de uma classe no arquivo de configuração não implica necessariamente a existência de imagens ou anotações correspondentes a ela no conjunto de dados. Algumas classes estão previstas na estrutura do projeto, mas ainda possuem representação limitada nesta versão do dataset.
Em versões futuras, pretende-se ampliar a coleta e a seleção de imagens, e aprimorar os processos de anotação para aumentar a representatividade dessas classes. Entre classes com excassez ou nenhuma presença estão: elevador, porta_automatica, sinalizacao_braille, sinalizacao_sonora.


Os identificadores numéricos devem ser preservados durante a anotação, exportação, treinamento e utilização do modelo, pois representam a correspondência entre os rótulos e os nomes das classes.

## 3. Estrutura do Dataset

O conjunto de dados está organizado em dois subconjuntos: treinamento e validação.

```text
Accessibility-Dataset/
├── images.zip
├── labels.zip
├── data.yaml
├── README.md
└── SOURCES_AND_LICENSES.md
```

- `images.zip`: arquivos de imagem organizados em subconjuntos de treinamento e validação.
- `labels.zip`: anotações de caixas delimitadoras no formato YOLO.
- `data.yaml`: arquivo de configuração do dataset, contendo os nomes das classes e os caminhos utilizados.
- `SOURCES_AND_LICENSES.md`: documentação das fontes originais, informações de atribuição e detalhes sobre as respectivas licenças.

## 4. Anotações

Todas as caixas delimitadoras foram criadas manualmente utilizando a ferramenta MakeSense.
As anotações foram exportadas no formato YOLO e organizadas nos subconjuntos de treinamento e validação.
As anotações originais dos datasets de origem não foram incorporadas a este projeto.

## 5. Fontes do Dataset

As imagens foram selecionadas a partir de diferentes datasets e repositórios de dados publicamente disponíveis.
As informações detalhadas sobre as fontes originais, suas respectivas licenças e os requisitos de atribuição estão disponíveis no arquivo `SOURCES_AND_LICENSES.md`.

## 6. Aplicações Pretendidas

Este dataset destina-se a pesquisas acadêmicas e experimentações nas seguintes áreas:

- Visão computacional;
- Detecção de objetos;
- Reconhecimento de elementos de acessibilidade;
- Tecnologias assistivas;
- Avaliação da acessibilidade em vários ambientes.

## 7. Citação

Caso utilize este dataset em trabalhos acadêmicos, recomenda-se citar seu registro no Zenodo:

**DOI:** [10.5281/zenodo.24591261](https://doi.org/10.5281/zenodo.24591261)

## 8. Agradecimentos

Agradecemos aos autores e às instituições responsáveis pela disponibilização pública dos datasets utilizados como fontes de imagens para este projeto.