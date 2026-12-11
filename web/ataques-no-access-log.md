# Ataques web no access.log

O formato *combined* do Apache e do Nginx guarda IP, data, método, caminho, status, tamanho, referer e user-agent:

```
198.51.100.7 - - [11/Dec/2026:03:14:07 -0300] "GET /produto?id=1%27%20OR%201=1-- HTTP/1.1" 500 312 "-" "sqlmap/1.8"
```

## O que procurar

| Ataque | Sinal no log | ATT&CK |
|---|---|---|
| SQL injection | `' OR 1=1`, `UNION SELECT`, `sleep(` | T1190 |
| XSS | `<script`, `onerror=`, `javascript:` | T1190 |
| Path traversal | `../` repetido, `/etc/passwd` | T1190 |
| Web shell | `cmd=`, `shell.php` respondendo 200 | T1505.003 |
| Scanner | user-agent `nikto`, `sqlmap`, `gobuster` | T1595.002 |
| Força bruta de diretório | muitos 404 seguidos do mesmo IP | T1595.003 |

## Pegadinhas

- **Decodificar antes de comparar.** O payload chega como `%27%20OR`, e às vezes codificado duas vezes (`%2527`). Sem decodificar, a regra não vê nada.
- **O status muda a gravidade.** Um `../../etc/passwd` que voltou 404 é tentativa; se voltou 200, o arquivo pode ter saído. Mesma regra, outra prioridade.
- **User-agent é declarado pelo cliente.** Pegar `sqlmap` no UA é fácil, mas qualquer atacante troca. Serve como sinal extra, nunca como única prova.

Implementado em: [tocaia/src/rules.js](https://github.com/KevsCosta/tocaia/blob/main/src/rules.js)
