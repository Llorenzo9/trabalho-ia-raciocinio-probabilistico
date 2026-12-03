
# Questão 1 — Raciocínio Probabilístico

## Descrição do problema

O problema consiste em construir uma Rede Bayesiana para representar o funcionamento de um farol de bicicleta alimentado por um dínamo. O objetivo é analisar como as condições da rua, o estado dos componentes e a geração de tensão influenciam o funcionamento da luz.

## (a) Estrutura da Rede Bayesiana

As variáveis utilizadas são:

- Str: condição da rua.
- Flw: volante do dínamo desgastado.
- R: dínamo deslizante.
- V: dínamo mostra tensão.
- B: lâmpada em boas condições.
- K: cabo em boas condições.
- Li: luz ligada.

As relações causais são representadas pelas seguintes arestas:

- Str → R
- Flw → R
- R → V
- V → Li
- B → Li
- K → Li

A estrutura representa a influência das condições externas e dos componentes sobre o funcionamento do farol.

## (b) Tabelas de Probabilidades Condicionais (CPTs)

As variáveis Str, Flw, B e K são independentes entre si, conforme estabelecido no enunciado.

### 1. Condição da rua (Str)

| Estado | Probabilidade |
|---|---:|
| dry | 0.50 |
| wet | 0.30 |
| snow_covered | 0.20 |

### 2. Volante desgastado (Flw)

| Estado | Probabilidade |
|---|---:|
| true | 0.20 |
| false | 0.80 |

### 3. Lâmpada em boas condições (B)

| Estado | Probabilidade |
|---|---:|
| true | 0.95 |
| false | 0.05 |

### 4. Cabo em boas condições (K)

| Estado | Probabilidade |
|---|---:|
| true | 0.95 |
| false | 0.05 |

### 5. Dínamo deslizante (R)

| Str | Flw | P(R=true) |
|---|---|---:|
| dry | true | 0.40 |
| dry | false | 0.05 |
| wet | true | 0.70 |
| wet | false | 0.20 |
| snow_covered | true | 0.90 |
| snow_covered | false | 0.60 |

Para cada combinação, P(R=false) é o complemento de P(R=true).

### 6. Dínamo mostra tensão (V)

| R | P(V=true) |
|---|---:|
| true | 0.10 |
| false | 0.95 |

A variável V depende somente de R, conforme as independências indicadas no enunciado.

### 7. Luz ligada (Li)

A tabela abaixo corresponde aos valores fornecidos pelo professor.

| V | B | K | P(Li=true) |
|---|---|---|---:|
| true | true | true | 0.99 |
| true | true | false | 0.01 |
| true | false | true | 0.01 |
| true | false | false | 0.001 |
| false | true | true | 0.30 |
| false | true | false | 0.005 |
| false | false | true | 0.005 |
| false | false | false | 0 |

## (c) Valores plausíveis das probabilidades

Os valores atribuídos às variáveis foram escolhidos para completar as tabelas de probabilidades condicionais que não foram fornecidas.

As probabilidades respeitam o intervalo entre zero e um, e os eventos complementares somam um.

Esses valores representam hipóteses utilizadas na construção do modelo, não medições reais do sistema.

## (d) Ausência de uma aresta direta entre Str e Li

A condição da rua influencia o deslizamento do dínamo, que influencia a geração de tensão. A tensão, por sua vez, influencia o funcionamento da luz.

O caminho causal é:

Str → R → V → Li

Além disso, a probabilidade da luz ligada depende diretamente de V, B e K.

Conforme as independências apresentadas no enunciado:

P(Li | V, R) = P(Li | V)

Isso indica que, conhecido o estado de V, conhecer R não acrescenta informação sobre Li.

Portanto, não existe uma relação causal direta entre Str e Li. A influência ocorre indiretamente por meio de R e V.

## (e) Cálculo de P(V | Str = snow_covered)

Deseja-se calcular a probabilidade de o dínamo mostrar tensão quando a condição da rua é snow_covered.

Utilizando a regra da probabilidade total:

P(V | Str) = Σ P(V | R) × P(R | Str, Flw) × P(Flw)

Primeiramente, temos:

P(Flw=true) = 0.20

P(Flw=false) = 0.80

Para a condição snow_covered:

P(R=true | snow,true) = 0.90

P(R=true | snow,false) = 0.60

Calculando a probabilidade de R ser verdadeiro:

P(R=true | snow) = (0.90 × 0.20) + (0.60 × 0.80)

P(R=true | snow) = 0.18 + 0.48

P(R=true | snow) = 0.66

Consequentemente:

P(R=false | snow) = 1 - 0.66 = 0.34

Agora utilizamos os valores da tabela de V:

P(V=true | R=true) = 0.10

P(V=true | R=false) = 0.95

Aplicando a regra da probabilidade total:

P(V=true | snow) = (0.10 × 0.66) + (0.95 × 0.34)

P(V=true | snow) = 0.066 + 0.323

P(V=true | snow) = 0.389

### Resultado

A probabilidade de o dínamo mostrar tensão quando a rua está coberta de neve é de:

**38,9%**

## Conclusão

A construção da Rede Bayesiana permitiu representar as relações de dependência e independência entre os componentes do sistema de iluminação da bicicleta.

Por meio das tabelas de probabilidades condicionais e da regra da probabilidade total, foi possível calcular a probabilidade de geração de tensão em uma condição específica da rua.
