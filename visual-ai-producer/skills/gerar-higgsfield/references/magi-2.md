# MAGI-2 (`magi_2`)

Guia público do Higgsfield:
https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work.
O que está abaixo foi medido no lote E da Tradebras (27 a 29/11/2026,
`tradebras-planning/producao/registro.md`) e vale sobre o guia quando os dois
divergem.

## Quando usar

Clipe com quadro de início e de fim que precisa terminar no quadro de saída:
o MAGI-2 crava a saída com 1 a 2 px. Só com quadro de início virou esteira;
não use assim. Não aceita referência junto com o par (`start_image and
end_image cannot be combined with reference media`).

## Chamada

```bash
higgsfield generate create magi_2 --prompt "$(cat <prompt.txt>)" \
  --start-image <ini-1920x1080.png> --end-image <fim-1920x1080.png> \
  --duration 4 --aspect_ratio 16:9 --resolution 1080p \
  --generate_audio false --enhance_prompt false --seed <N> --wait
```

- Só 1080p. Quadros de entrada em 1920x1080.
- `generate_audio` vem ligado por padrão: sempre `false`.
- `enhance_prompt false` e seed fixa, para a próxima tentativa mudar uma
  coisa só (texto, um quadro ou a seed).
- 2,5 créditos por segundo: 10 num clipe de 4 s.

## O que ele faz com o clipe

- Sai em 1920x1080 a 25 q/s com um quadro quase repetido por segundo (q025,
  q050, q075...): cadência de 24 embrulhada em 25. O portão conta, mas não
  reprova por isso.
- Arranca em velocidade cheia, desacelera e congela os últimos ~4 quadros,
  mesmo com o texto pedindo fim em movimento. Se a emenda com o clipe seguinte
  precisa de movimento, ela sai do último quadro que ainda anda (no lote E,
  `cena-06-v12-q102` virou o início da subida).
- Tudo o que difere entre os dois quadros vira metamorfose (carreta que muda
  de comprimento, pista que ganha faixa). O par só difere no que se move.

## Formato do prompt

Inglês, de 110 a 200 palavras, blocos rotulados nesta ordem:

| Bloco | Diz |
|---|---|
| `SCENE CONTEXT:` | uma frase: plano contínuo e mudo, hora, lugar |
| `FIRST AND LAST FRAME:` | o primeiro é exatamente a imagem de início, o último exatamente a de fim; só o que muda entre eles, e o que fica no lugar |
| `CAMERA:` | um movimento, em metros e segundos, velocidade, horizonte; sem zoom, sem corte |
| sujeito (`TRUCK:`, `LOAD:`) | tempos: `0.0s to 2.8s: ...`, rígido, rodas girando |
| `PHYSICS:` | o chão é fixo e o sujeito passa por ele; sombra presa |
| `POSITIVE LOCKS:` | o mesmo sujeito, o único veículo, sem gente, sem texto |

O guia público fecha com uma linha de som; aqui o áudio sai desligado e a
linha não entra.

Exemplos do formato, em `tradebras-planning/producao/prompts/lote-e/`:
`guindaste-v02.txt` (câmera parada, só a carga desce; passou no portão),
`cena-06-v12.txt` (voo com recuo e subida; pontas dentro de 2 px, falhou no
fim congelado e na janela do celular), `cena-07-v11.txt` (subida até dentro
da nuvem, 8 s; reprovado no movimento do chão e no ângulo da câmera). O formato segurou as
pontas nos três; o resto é do par e do modelo.
