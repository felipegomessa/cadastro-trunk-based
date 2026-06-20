# API de Cadastro — Cenário 3 (Trunk-Based Development)

Projeto fictício da disciplina de **Gerência de Configuração de Software (GCS)** usado para
demonstrar **Trunk-Based Development (TBD)**.

## Contexto do cenário

> Equipe experiente, cultura DevOps consolidada. Branches de **vida curta** integradas
> rapidamente à `main`. Entrega contínua: mesclar na `main` = entrega concluída.

## Como o TBD é aplicado aqui

1. Existe **uma única branch de longa duração**: a `main`.
2. Cada tarefa usa uma branch temporária no padrão `feature-*`, que vive por **um ciclo de commit**.
3. Antes de integrar, a branch é **rebaseada** sobre a `main` para manter o **histórico linear**.
4. A integração é feita por **fast-forward** (sem merge commits).
5. Um workflow de CI roda em cada push, simulando o gate de testes antes da entrega.

## Histórico linear

Como usamos rebase + fast-forward, o `git log` da `main` é uma linha reta, sem merge commits.

## Integrante

- Felipe Antunes Gomes de Sá
