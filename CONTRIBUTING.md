# Como contribuir

Obrigado por querer ajudar! 💜 Este repositório é um guia em português sobre como criar skills para o Claude.

## Formas de contribuir

- 🐛 **Corrigir erros** — texto, links quebrados, instruções desatualizadas.
- 🧩 **Enviar um exemplo de skill** — algo útil e didático para a pasta `exemplos/`.
- 📝 **Melhorar o guia** — explicações mais claras, novas dúvidas no FAQ.
- 💡 **Sugerir ideias** — abra uma *issue*.

## Enviando um exemplo de skill

1. Crie uma pasta em `exemplos/<nome-da-skill>/` (minúsculas e hífens).
2. Inclua pelo menos o `SKILL.md`, escrito em português.
3. Valide:
   ```bash
   python3 scripts/validar_skill.py exemplos/<nome-da-skill>
   ```
4. Teste a skill de verdade no Claude e descreva no Pull Request quais pedidos você usou.
5. Adicione o exemplo na tabela "Exemplos prontos" do `README.md`.

**Regras para exemplos:**
- Nada de senhas, tokens, chaves de API ou dados pessoais reais.
- Scripts devem usar, de preferência, só a biblioteca padrão (ou listar as dependências).
- A skill deve fazer exatamente o que a descrição diz.

## Fluxo de Pull Request

```bash
git checkout -b minha-contribuicao
# faça as alterações
git commit -m "Adiciona exemplo de skill X"
git push origin minha-contribuicao
```

Depois abra o Pull Request no GitHub explicando o que mudou e por quê.

## Estilo de escrita

- Português do Brasil, linguagem simples e direta.
- Frases curtas e exemplos concretos.
- Termos técnicos em inglês só quando forem o nome oficial (ex.: *frontmatter*, *prompt*).
