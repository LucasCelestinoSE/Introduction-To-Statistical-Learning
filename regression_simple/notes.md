# Regressão Linear + IA
**Autor:** Lucas Celestino  
**Data:** Fevereiro 2026

---

## 1. Regressão Linear Simples

A regressão linear simples baseia-se na seguinte fórmula:

$$Y \approx \beta_0 + \beta_1 X$$

Essa fórmula representa, de forma simplificada, uma **equação da reta**. Para entendermos corretamente, precisamos definir cada componente:

* **$Y$**: É a variável (quantitativa) que queremos prever com base nos dados disponíveis.
* **$X$**: É a variável preditora (ex: investimento em TV).
* **$\beta_0$**: O intercepto (onde a reta corta o eixo Y).
* **$\beta_1$**: O *slope* (inclinação, derivada ou coeficiente angular da reta).

### Exemplo Prático
Baseados em um conjunto de dados de marketing em diferentes meios (TV, Internet e rádio), podemos relacionar matematicamente as vendas. Podemos "regressar" **Vendas** em função da **TV** para encontrar essa relação:

$$Vendas \approx \beta_0 + \beta_1 \text{Tv}$$

---

## 2. Estimando os Coeficientes

Antes de iniciar a predição, precisamos estabelecer uma relação. Ou seja, utilizamos os dados já catalogados para estimar os coeficientes e criar o modelo.

Considerando os pares de dados observados:
$$(x_1, y_1), (x_2, y_2), \dots, (x_n, y_n)$$

Vamos pegar e saber que $\hat{y}_i$ **$\beta_0$**: + **$\beta_1$**: * **$xi$**: é  a predição de Y. Então o erroi é igual 
$\hat{ei}_i$ = **$yi$** - $\hat{y}_i$ representa o ith residual essa é a diferença entre the iésimo valor resposta observado e o iésimo resposta valor que foi previsto pelo nosso modelo linear. Nós definimos a residual soma de quadrados ( Residual Sum of Squares RSS) como
$$RSS = e_1^2 + e_2^2 + \dots + e_n^2$$

Ou equivalentemente como
$$RSS = \sum_{i=1}^{n} (y_i - \hat{\beta}_0 - \hat{\beta}_1 x_i)^2$$
