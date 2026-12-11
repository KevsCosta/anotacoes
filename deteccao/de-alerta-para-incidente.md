# De alerta para incidente

Um alerta sozinho diz "algo estranho aconteceu". Um incidente junta vários alertas que contam a mesma história.

## A ideia

Agrupar alertas pela origem (o IP) e olhar quantas **táticas** do MITRE ATT&CK eles cobrem:

```
reconhecimento → acesso inicial → escalada de privilégio → persistência
  (scanner)       (login SSH)        (sudo bash)            (useradd)
```

Uma tática isolada costuma ser ruído. Várias táticas do mesmo IP, em ordem, é um ataque andando.

## O problema da atribuição

Nem todo evento tem IP. Um `sudo` ou um `useradd` no `auth.log` só traz o **usuário**. Para ligar esse evento ao atacante:

1. achar o último login com sucesso desse usuário antes do evento;
2. herdar o IP de origem desse login.

Sem esse passo, a escalada de privilégio fica solta e o incidente parece menor do que é.

## Critério usado na Tocaia

- vira incidente quando tem 2 ou mais táticas, ou um alerta crítico;
- 3 ou mais táticas sobem o incidente para crítico.

Implementado em: [tocaia/src/engine.js](https://github.com/KevsCosta/tocaia/blob/main/src/engine.js)
