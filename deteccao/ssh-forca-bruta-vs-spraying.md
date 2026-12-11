# SSH: força bruta x password spraying

Os dois aparecem no `auth.log` como uma enxurrada de `Failed password`, mas o formato é diferente.

| | Força bruta (T1110.001) | Password spraying (T1110.003) |
|---|---|---|
| Usuários | poucos, geralmente um só | muitos, cada um tentado poucas vezes |
| Senhas | muitas por usuário | uma ou duas por usuário |
| Por que o atacante faz assim | quer um alvo específico | foge do bloqueio de conta por tentativas |

## Como separar na regra

Contar falhas por IP numa janela de tempo não basta: as duas técnicas disparam igual. O que separa é olhar por **usuário**:

- força bruta: um mesmo usuário com muitas falhas vindas do mesmo IP (na Tocaia: 10 ou mais em 5 minutos);
- spraying: muitos usuários **distintos** vindos do mesmo IP (na Tocaia: 6 ou mais em 10 minutos).

Sem essa separação, um spraying também acende o alerta de força bruta e o analista recebe dois alertas para o mesmo evento.

## O alerta que importa de verdade

Falha de login é ruído de internet. O que interessa é um **login com sucesso logo depois** de uma sequência de falhas do mesmo IP: aí a senha caiu. Esse é o alerta crítico.

```
Failed password for deploy from 203.0.113.45 port 51234 ssh2
Failed password for deploy from 203.0.113.45 port 51236 ssh2
...
Accepted password for deploy from 203.0.113.45 port 51302 ssh2
```

## Onde ver isso

- Debian/Ubuntu: `/var/log/auth.log`
- RHEL/Fedora: `/var/log/secure`
- Com systemd: `journalctl -u ssh` (ou `-u sshd`)

Implementado em: [tocaia/src/rules.js](https://github.com/KevsCosta/tocaia/blob/main/src/rules.js)
