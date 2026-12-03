# 6. Perguntas frequentes

### Preciso saber programar para criar uma skill?
Não. Uma skill pode ser só um `SKILL.md` com instruções em texto. Scripts são opcionais.

### Em que idioma escrevo a skill?
Pode ser em português. Escreva no idioma que for mais natural para você e para quem vai manter a skill. A descrição deve conter as palavras que os usuários de fato vão usar (se eles escrevem em português, use português).

### Quantas skills posso instalar?
Várias. Como só nome e descrição ficam sempre carregados, ter muitas skills custa pouco. O cuidado é evitar **descrições sobrepostas**, que confundem a escolha.

### Minha skill não está sendo usada. E agora?
1. Confirme que ela está instalada e ativada.
2. Abra uma **conversa nova** (skills recém-instaladas podem não aparecer em conversas antigas).
3. Reescreva a descrição com mais gatilhos e sinônimos.
4. Teste pedindo explicitamente: _"use a skill ata-de-reuniao"_. Se funcionar assim, o problema é a descrição.

### Ela é usada quando não deveria.
A descrição está ampla demais. Seja mais específico e, se ajudar, diga quando **não** usar.

### O upload do .zip deu erro.
- O `SKILL.md` está dentro da pasta da skill, e a pasta está dentro do zip?
- O frontmatter começa e termina com `---`?
- O `name` usa só minúsculas, números e hífens?
- A descrição tem até 1024 caracteres e nenhum `<` ou `>`?

Rode `python3 scripts/validar_skill.py <pasta>` para checar tudo isso.

### Posso usar a mesma skill no Claude.ai e no Claude Code?
Sim, o formato é o mesmo. Só muda a forma de instalar (zip no Claude.ai, pasta no Claude Code).

### Skills podem acessar a internet ou meus arquivos?
Uma skill é só instrução + arquivos. O que o Claude consegue acessar depende do ambiente (execução de código, conectores, permissões). A skill não ganha poderes extras por si só.

### Posso colocar uma senha ou chave de API na skill?
**Não.** Skills são feitas para serem compartilhadas. Use variáveis de ambiente ou o gerenciador de segredos da sua plataforma.

### Qual a diferença entre skill e MCP/conector?
O **conector (MCP)** dá ao Claude acesso a um sistema (CRM, Drive, banco de dados). A **skill** ensina o Claude **como** fazer uma tarefa. Eles se completam: uma skill pode ensinar o jeito certo de usar um conector.

### Onde encontro mais exemplos?
- Neste repositório, em [`exemplos/`](../exemplos)
- No repositório oficial: https://github.com/anthropics/skills

---

⬅️ Anterior: [5. Instalar e testar](05-instalar-e-testar.md) · 🏠 [Voltar ao início](../README.md)
