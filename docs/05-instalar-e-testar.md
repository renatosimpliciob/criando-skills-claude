# 5. Instalar e testar

A mesma pasta de skill funciona em vários lugares. Veja como usar em cada um.

> ⚠️ Menus e caminhos podem mudar. Se algo estiver diferente, consulte a [documentação oficial](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) e a [central de ajuda](https://support.claude.com).

## Claude.ai (web, desktop e app)

1. Empacote a skill em `.zip`:
   ```bash
   bash scripts/empacotar_skill.sh exemplos/ata-de-reuniao
   # gera: dist/ata-de-reuniao.zip
   ```
   O zip precisa ter a **pasta da skill** dentro, com o `SKILL.md` nela.
2. No Claude, abra **Configurações → Capacidades** (ou a área de **Skills**) e verifique se as skills estão habilitadas. A execução de código precisa estar ativa para skills com scripts.
3. Envie o arquivo `.zip` na opção de adicionar/enviar skill.
4. Ative a skill e abra uma conversa nova para testar.

> Você também pode pedir ao próprio Claude: _"crie uma skill que faça X"_. Ele monta o `SKILL.md` e oferece salvar.

**Planos Team/Enterprise:** os administradores podem precisar liberar skills para a organização e podem distribuir skills para toda a equipe.

## Claude Code (terminal)

O Claude Code procura skills em pastas específicas:

| Escopo | Caminho |
|--------|---------|
| Pessoal (todos os projetos) | `~/.claude/skills/<nome-da-skill>/SKILL.md` |
| Do projeto (vai junto no git) | `.claude/skills/<nome-da-skill>/SKILL.md` |

```bash
# Instalação pessoal
mkdir -p ~/.claude/skills
cp -r exemplos/ata-de-reuniao ~/.claude/skills/

# Instalação no projeto (compartilhada com o time via git)
mkdir -p .claude/skills
cp -r exemplos/ata-de-reuniao .claude/skills/
```

Depois, abra o Claude Code e peça algo que combine com a descrição. Skills também podem ser distribuídas dentro de **plugins**.

## API do Claude

Pela API, skills são enviadas e referenciadas na requisição, e rodam junto com a ferramenta de execução de código. O fluxo geral é:

1. Enviar a skill (endpoint de Skills) e guardar o ID retornado;
2. Referenciar esse ID no campo de skills/container da requisição de mensagens;
3. Habilitar a ferramenta de execução de código.

Como os nomes de endpoints e cabeçalhos *beta* mudam, siga o guia atual em https://docs.claude.com.

## Como testar de verdade

### 1. Teste de acionamento
Escreva pedidos que **deveriam** acionar a skill e pedidos parecidos que **não deveriam**:

| Pedido | Deve acionar? |
|--------|---------------|
| "faz a ata dessa reunião" | ✅ |
| "resume essa call" + transcrição | ✅ |
| "o que é uma ata notarial?" | ❌ |
| "marca uma reunião para amanhã" | ❌ |

### 2. Teste de qualidade
Para cada pedido que acionou, compare o resultado com o formato e as regras do `SKILL.md`.

### 3. Teste de borda
Entradas vazias, muito longas, em outro idioma, com dados faltando. A skill deve lidar bem (ou dizer claramente o que falta).

### 4. Compare com e sem skill
Rode o mesmo pedido com a skill desativada. Se o resultado for igual, talvez a skill não esteja agregando — ou não esteja sendo acionada.

## Dica: use a skill `skill-creator`

O Claude tem uma skill oficial chamada **skill-creator**, que entrevista você, escreve o rascunho, cria casos de teste e ajuda a melhorar a descrição. Peça: _"use o skill-creator para me ajudar a criar uma skill de…"_. O código dela está em https://github.com/anthropics/skills.

---

⬅️ Anterior: [4. Boas práticas](04-boas-praticas.md) · ➡️ Próximo: [6. FAQ](06-faq.md)
