# Detecção de Elementos de Acessibilidade com YOLO26

## 1. Sobre o Projeto

Este conjunto de dados foi desenvolvido para apoiar pesquisas em visão computacional, com o objetivo de desenvolver e treinar um modelo de detecção de objetos capaz de identificar elementos relacionados à acessibilidade em diversos ambientes. O dataset contém imagens que representam diferentes elementos de acessibilidade, anotadas manualmente com bounding boxes para tarefas de detecção de objetos. Sua composição foi realizada a partir de imagens selecionadas de datasets e repositórios de dados publicamente disponíveis. As anotações originais das fontes consultadas não foram reutilizadas. Todas as anotações presentes neste projeto foram criadas de forma independente, utilizando a ferramenta de anotação MakeSense.

A iniciativa parte da percepção da escassez de mecanismos de acessibilidade presentes na sociedade e das dificuldades enfrentadas por pessoas com deficiência ao se depararem com ambientes que oferecem condições inadequadas para acesso e locomoção. Dessa forma, busca-se explorar formas de reconhecer esses elementos automaticamente, contribuindo para estudos e futuras aplicações voltadas à avaliação da acessibilidade.



## 2. Tecnologias Utilizadas

- **YOLO26:** arquitetura utilizada para detecção de objetos.
- **Python:** linguagem de programação utilizada no desenvolvimento.
- **Ultralytics:** biblioteca utilizada no treinamento e na execução do modelo.
- **MakeSense:** ferramenta utilizada para criação manual das anotações (*bounding boxes*).

## 3. Classes de Detecção

O projeto contempla 13 classes relacionadas a mecanismos e elementos de acessibilidade:

| ID | Classe |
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


## 4. Estrutura do Projeto

```text
yolo26-acessibilidade/
├── README.md
├── .gitignore
├── treinamento/
│   ├── README.md
│   ├── SOURCES_AND_LICENSES.md
│   ├── data.yaml
│   └── treinamento.py
├── resultados/
│   └── yolo26s-1024/
└── validar_yolo26.py
```

## 5. Treinamento e Validação

O treinamento e a validação do modelo são realizados por meio dos scripts Python disponíveis no projeto.

O arquivo `treinamento/data.yaml` contém as configurações do dataset, incluindo os caminhos das imagens e anotações, além da identificação das classes.

Para executar os procedimentos, é necessário ter o ambiente Python configurado, instalar as dependências utilizadas pelo projeto e disponibilizar o dataset na estrutura de diretórios indicada no arquivo de configuração.

## 6. Resultados

Os principais resultados do treinamento estão disponíveis no diretório `resultados/yolo26s-1024/`.

Nele estão reunidos gráficos de desempenho, matrizes de confusão, curvas de precisão e recall, histórico de métricas e parâmetros utilizados no treinamento.
Esses arquivos permitem acompanhar e analisar o comportamento do modelo durante o processo de treinamento.

## 7. Dataset

O conjunto de dados utilizado no projeto está disponibilizado no Zenodo.
**DOI:** [10.5281/zenodo.24591261](https://doi.org/10.5281/zenodo.24591261)

O dataset reúne imagens obtidas de diferentes fontes públicas, com anotações de caixas delimitadoras criadas manualmente para este projeto. Informações sobre as fontes e respectivas licenças estão documentadas em `treinamento/SOURCES_AND_LICENSES.md`.

## 8. Trabalhos Futuros

Observação: a definição de uma classe no arquivo de configuração não implica necessariamente a existência de imagens ou anotações correspondentes a ela no conjunto de dados. Algumas classes estão previstas na estrutura do projeto, mas ainda possuem representação limitada nesta versão do dataset.
Entre as melhorias previstas estão a ampliação do dataset e o aprimoramento das anotações, com o objetivo de detectar classes com identificações escassas, especialmente elevadores, portas automáticas, sinalização em Braille e sinalização sonora.
Também se pretende explorar novos treinamentos e formas de detecção para melhorar a capacidade de reconhecimento dos elementos de acessibilidade.
