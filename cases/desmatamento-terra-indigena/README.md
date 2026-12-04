# Desmatamento na Terra Indígena Igarapé Lage (RO): visão computacional com imagens de satélite

🇧🇷 Português · [🇺🇸 English](README.en.md)

![NDVI e máscara de vegetação (Otsu), 2013 e 2023](img/ndvi_otsu_2013_2023.png)
<sub>Dentro do limite oficial da TI. À esquerda, o NDVI; à direita, a vegetação segmentada com Otsu (OpenCV). Em 2023 aparecem aberturas novas nas bordas leste e oeste.</sub>

## Problema

Garimpo e extração ilegal em Terras Indígenas costumam deixar rastro de desmatamento. **Dá para monitorar a perda de floresta de uma TI de forma barata, repetível e com dados públicos, e apontar onde a fiscalização deve olhar primeiro?** O projeto mede a cobertura vegetal da TI Igarapé Lage (Rondônia, povo Pakaa Nova, 107.321 ha) ano a ano, de 2013 a 2023.

## Dados

| Fonte | Uso | Licença |
|---|---|---|
| **Landsat 8, Collection 2, Level 2** (USGS/NASA), via **Google Earth Engine** | Reflectância de superfície, mediana anual com máscara de nuvem e sombra | Domínio público |
| **FUNAI**, camada `tis_poligonais` | Limite oficial da TI, salvo em [`data/ti_igarape_lage_funai.geojson`](data/ti_igarape_lage_funai.geojson) | Dado público |
| **MapBiomas**, Coleção 9 | Validação: % de floresta (classes 3 e 6) no mesmo polígono | Dado aberto, com citação do MapBiomas |

## Abordagem

1. **Extração no Earth Engine:** coleção Landsat 8 filtrada por ano, máscara de nuvem, nuvem dilatada e sombra (`QA_PIXEL`), mediana anual e fator de escala da reflectância.
2. **NDVI** = (NIR − Vermelho) / (NIR + Vermelho), baixado como matriz NumPy (grade de 30 m, cerca de 1,2 milhão de pixels dentro da TI).
3. **Visão computacional com OpenCV:** segmentação da vegetação por **limiar automático de Otsu** (`cv2.threshold` com `THRESH_OTSU`), calculado só com os pixels da TI, e comparação com o limiar fixo da versão anterior.
4. **Série anual de 2013 a 2023** e **validação com o MapBiomas**.

**Stack:** Python, Google Earth Engine, OpenCV, NumPy, pandas, Matplotlib.

## Resultado

![Série 2013-2023](img/serie_cobertura_2013_2023.png)

| | 2013 | 2019 | 2022 | 2023 | Variação 2013 → 2023 |
|---|---|---|---|---|---|
| Vegetação densa (NDVI + Otsu) | 99,21% | 99,05% | 98,64% | **97,91%** | **−1,30 p.p.** (≈ 1.400 ha) |
| Floresta (MapBiomas) | 98,23% | 98,03% | 97,38% | **96,42%** | **−1,81 p.p.** (≈ 1.900 ha) |

- **A TI segue quase toda florestada, mas a perda acelerou.** As duas fontes, independentes, mostram estabilidade até 2018–2019 e queda depois. A maior perda foi em 2023: −0,73 p.p. pelo Otsu e −0,96 p.p. pelo MapBiomas, só nesse ano.
- **Onde olhar:** as aberturas novas de 2023 se concentram nas **bordas leste e oeste**, o padrão típico de avanço a partir das divisas. São as áreas para priorizar na verificação com imagens de maior resolução ou em campo.
- **O método foi validado:** o NDVI com Otsu acompanha a tendência do MapBiomas, que é a referência nacional de uso do solo.

## Versão 1 (2023) e o que mudou

A [primeira versão](<Análise_de_desmatamento_ilegal_Terra_Indígena.ipynb>) chegava a 83,79% de vegetação em 2013 e 79,06% em 2023. A revisão encontrou três problemas, corrigidos no [notebook v2](desmatamento_ti_igarape_lage_v2.ipynb):

| Problema na v1 | Efeito | Correção na v2 |
|---|---|---|
| A área era um retângulo em volta da TI | Incluía fazendas de fora, o que baixava o percentual e inflava a perda | Polígono oficial da FUNAI |
| A máscara de nuvens usava o bit de **neve** no lugar do de **sombra de nuvem** | Sombras contavam como "não vegetação" | Máscara de nuvem, nuvem dilatada e sombra |
| NDVI calculado sobre os valores brutos (DN), com limiar fixo de 170 | Com reflectância corrigida, o limiar de 170 classifica 100% como vegetação | Reflectância escalada e limiar automático de Otsu |

## Como rodar

Notebook: [`desmatamento_ti_igarape_lage_v2.ipynb`](desmatamento_ti_igarape_lage_v2.ipynb), que tem o botão "Open in Colab".

1. Ter um projeto Google Cloud registrado no Earth Engine (gratuito para uso não comercial).
2. No Colab, definir o projeto (`os.environ["EE_PROJECT"] = "seu-projeto"`) e executar tudo. O polígono é lido do repositório; não precisa de Google Drive.
3. Localmente: `pip install earthengine-api opencv-python-headless numpy pandas matplotlib`, `earthengine authenticate` e `EE_PROJECT=seu-projeto jupyter execute desmatamento_ti_igarape_lage_v2.ipynb`.

**Testado em 04/12/2026:** execução local completa, sem erros.

## Limitações

- **NDVI e Otsu medem vegetação densa, não a causa da perda:** não distinguem garimpo, queimada, roça indígena ou seca. Atribuir causa exige imagens de maior resolução ou dados de campo.
- **A resolução de 30 m** não capta clareiras pequenas nem degradação sob o dossel (corte seletivo).
- **Composições anuais** suavizam eventos dentro do ano. Para alerta rápido, o ideal é cruzar com os alertas do DETER (INPE).
- O limite da FUNAI foi atualizado em 2015. A área calculada no Earth Engine (107.827 ha) difere 0,5% da oficial (107.321 ha), por diferença de projeção.

## Próximos passos

- Estender a análise às TIs vizinhas de Rondônia e montar um ranking de perda anual.
- Usar Sentinel-2 (10 m) nas bordas onde surgiram as aberturas de 2023.
- Gerar alerta automático quando a perda anual passar de um limite, cruzando com o DETER e o PRODES.
