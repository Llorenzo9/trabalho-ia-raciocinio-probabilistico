
Trabalho – Raciocínio Probabilístico

Questão 1 – Rede Bayesiana

a) Estrutura da rede

A rede bayesiana representa as relações entre as partes do sistema de iluminação da bicicleta.

As variáveis utilizadas são:

* Str: condição da rua;
* Flw: estado do volante do dínamo;
* R: dínamo deslizando;
* V: dínamo apresentando tensão;
* B: lâmpada funcionando;
* K: cabo funcionando;
* Li: luz acesa.

As relações entre as variáveis ficam assim:

Str ──┐
      ├──> R ───> V ───> Li
Flw ──┘                  ↑
                         │
B ───────────────────────┤
                         │
K ───────────────────────┘

b) Tabelas de probabilidade

Como o enunciado não fornece todas as probabilidades, foram escolhidos valores para completar as tabelas. Os valores representam situações possíveis para o funcionamento do dínamo.

Probabilidades iniciais:

Variável	Probabilidade
Str = dry	0,50
Str = wet	0,30
Str = snow_covered	0,20
Flw = worn	0,20
Flw = not worn	0,80
B = true	0,95
B = false	0,05
K = true	0,98
K = false	0,02

Probabilidade de o dínamo deslizar (R):

Str	Flw	P(R = true)
dry	not worn	0,02
dry	worn	0,10
wet	not worn	0,20
wet	worn	0,45
snow_covered	not worn	0,55
snow_covered	worn	0,80

Probabilidade de o dínamo apresentar tensão (V):

R	P(V = true)
true	0,10
false	0,95

Para a variável Li, foram utilizadas as probabilidades fornecidas pelo próprio enunciado:

V	B	K	P(Li = true)
true	true	true	0,99
true	true	false	0,01
true	false	true	0,01
true	false	false	0,001
false	true	true	0,30
false	true	false	0,005
false	false	true	0,005
false	false	false	0

Para obter a probabilidade de Li ser falsa, basta subtrair o valor de Li verdadeira de 1.

c) Escolha das probabilidades

Os valores foram escolhidos considerando que ruas molhadas ou cobertas de neve podem aumentar a chance de o dínamo deslizar. Também foi considerado que um volante desgastado aumenta essa possibilidade.

Por isso, a chance de deslizamento é maior quando a rua está coberta de neve e o volante está desgastado.

d) Ausência de ligação direta entre Str e Li

Na rede construída, não existe uma ligação direta entre Str (condição da rua) e Li (luz acesa).

Isso acontece porque a condição da rua influencia o deslizamento do dínamo, que interfere na geração de tensão. A tensão, junto com o estado da lâmpada e do cabo, influencia o funcionamento da luz.

Portanto, existe uma influência indireta de Str sobre Li, passando pelas variáveis R e V.

e) Cálculo de P(V | Str = snow_covered)

Primeiro, calculamos a probabilidade de o dínamo deslizar quando a rua está coberta de neve:

P(R = true | Str = snow_covered)

= (0,20 × 0,80) + (0,80 × 0,55)

= 0,16 + 0,44

= 0,60

Logo:

P(R = false | Str = snow_covered) = 1 - 0,60 = 0,40

Agora usamos as probabilidades da tabela de V:

P(V = true | Str = snow_covered)

= P(V = true | R = true) × P(R = true | Str = snow_covered)

* P(V = true | R = false) × P(R = false | Str = snow_covered)

Substituindo os valores:

= (0,10 × 0,60) + (0,95 × 0,40)

= 0,06 + 0,38

= 0,44

Assim, considerando as probabilidades escolhidas, a chance de o dínamo apresentar tensão quando a rua está coberta de neve é de 44%.

Conclusão

A rede bayesiana permite representar como as condições da rua e o estado dos componentes da bicicleta influenciam o funcionamento da iluminação. O cálculo mostrou que, com os valores adotados, a probabilidade de o dínamo apresentar tensão em uma rua coberta de neve é de 44%.
