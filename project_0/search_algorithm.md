CS50 - Introduction to AI with Python

# Glossary

## Agent

Entity that perceivesits environment and acts upont that environment

## State 

A configuration of the agent and its environment

## Actions

Choices that can be made in a state. Actions can be understand as a Function. 

```
def ACTIONS(s) -> returns the set of actions that can be executed in state s.
```

## Transition model

A description of what state results from performing any applicable action in any state.

```
def RESULT(s, a) -> returns the state resulting from a performing action a in state s
```

## State space

THe set of all states reachable from the initial state by any sequence of actions.

## Goal test

Wat to determine whether a given state is a goal state.


## Path cost

Numerical cost associated with a given path.

## Greedy Search Algorithm

Usa uma função de heurística h(n) para determinar o quão perto estamos do nosso objetivo, e ao precisar fazer uma decisão, opta por escolher o valor que está
mais próximo ao valor do objetivo. Pode se usar o Manhattan algoritmo para listar a distância de cada célula até o objetivo, ver a aula 1 do CS50 para relembrar

## A* Search Algorithm

O A* possui a mesma ideia do Greedy, porém além de olhar apenas para a função de heurística, ele também leva em consideração os passos (ou o esforço necessário) para se chegar à determinada célula, vamos chamar de g(n), nesse caso, a decisão de qual caminho escolher, deve ser feita com base no g(n) + h(n), e escolhendo
a opção mais próxima do objetivo final


## Minimax Algorithm

Utilizado em jogos de turnos, como jogo da velha, damas, xadrez. Nesse algoritmo há 2 jogadores, um que tenta MINIMIZAR a pontuação e outro que tenta MAXIMIZAR a pontuação, nessa caso tentando levar o jogador mais próximo da vitória, o jogador MIN ganha com o placar -1 e o jogador MAX ganha com o placar 1. 0 significa empate entre os jogadores.