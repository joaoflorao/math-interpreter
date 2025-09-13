# Interpretador de Equações Matemáticas

## Vocabulário

O vocabulário é o conjunto de símbolos ou tokens que o analisador léxico (tokenizer) reconhece. <br> 
Nesta implementação, serão utilizados os seguintes:

- `NUMERO`: Um número inteiro ou decimal (ex: 2, 3.14, 0.5)
- `PLUS`: O operador de adição `+`
- `MINUS`: O operador de subtração `-`
- `TIMES`: O operador de multiplicação `*`
- `DIVIDE`: O operador de divisão `/`
- `POWER`: O operador de exponenciação `^`
- `LPAREN`: Parêntese esquerdo `(`
- `RPAREN`: Parêntese direito `)`

## Gramática

A gramática define a estrutura das expressões válidas e pode ser representada usando Backus-Naur Form (BNF):


### Detalhamento

- **EXPRESSAO**: Um termo ou expressão seguido por adição/subtração de outro termo.  
- **TERMO**: Um fator ou termo seguido por multiplicação/divisão de outro fator.  
- **FATOR**: Uma potência ou expressão entre parênteses.  
- **POTENCIA**: Um unário ou unário seguido de exponenciação (associatividade à direita).  
- **UNARIO**: Um número ou negação de outro unário.

## Considerações Importantes

- **Precedência de operadores**:  
  `^` > `*`, `/` > `+`, `-`

- **Associatividade**:  
  - `+`, `-`, `*`, `/` são **associativos à esquerda**  
    Ex: `a - b - c` → `(a - b) - c`  
  - `^` é **associativo à direita**  
    Ex: `a ^ b ^ c` → `a ^ (b ^ c)`

- **Parênteses**: Alteram a precedência padrão.  

- **Bibliotecas proibidas**:  
  `ast`, `shlex`, `ply`, `sympy`

## Limitações

- Aceita apenas números, operadores básicos (`+`, `-`, `*`, `/`, `^`) e parênteses.  
- Não suporta funções, variáveis ou outros tipos de expressões.

## Objetivos

- Implementar um programa capaz de interpretar e calcular o valor de qualquer expressão válida, <br>
construindo também a Árvore de Sintaxe Abstrata (AST), que pode ser mostrada graficamente <br>
utilizando a biblioteca `graphviz`.

## Exemplos de Expressões Válidas

1. `3 + 4 * 2` = `11.0` <br> <br>
    ![AST da expressão 1](images/ast_tree_example_1.png) <br>
    *Explicação*: Multiplicação primeiro (4*2=8), depois adição (3+8=11) <br> <br>

2. `(5 - 2) * 3` = `9.0` <br> <br>
   ![AST da expressão 2](images/ast_tree_example_2.png) <br>
   *Explicação*: Parênteses primeiro (5-2=3), depois multiplicação (3*3=9) <br> <br>

3. `2 ^ 3 ^ 2` = `512.0` <br> <br>
   ![AST da expressão 3](images/ast_tree_example_3.png) <br>
   *Explicação*: Exponenciação à direita: 2^(3^2) = 2^9 = 512 <br> <br>

4. `10 / 2 - 1 + 3 * 0.5` = `5.5` <br> <br> 
   ![AST da expressão 4](images/ast_tree_example_4.png) <br>
   *Explicação*: 10/2=5 → 5-1=4 → 3*0.5=1.5 → 4+1.5=5.5 <br> <br>

5. `2 + (3 * (4 - 1) ^ 2) / 5` = `7.4` <br> <br>
   ![AST da expressão 5](images/ast_tree_example_5.png) <br>
   *Explicação*: Parênteses internos primeiro (4-1=3), exponenciação (3^2=9), 
   multiplicação (3*9=27), divisão (27/5=5.4), adição final (2+5.4=7.4) <br> <br>

## Exemplos de Expressões Inválidas

1. `2 + * 3` → operador `*` não pode seguir `+`  
2. `(5 + 3` → parêntese esquerdo não fechado  
3. `2 ^` → exponenciação sem operando direito  
4. `4a + 2` → caractere inválido (`a`)  
5. `2 + (3 * (4 - 1) /)` → operador sem operando à direita
