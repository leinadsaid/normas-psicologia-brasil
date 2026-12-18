# Como contribuir

Obrigado por ajudar a manter a base viva.

## O que é bem-vindo

- Tema do dia a dia faltando, com a pergunta do jeito que a psicóloga faz
- Sinônimo que ajuda a busca a achar a norma certa
- Norma nova, alteração ou revogação, com fonte oficial
- Correção de vigência, título ou resumo, com fonte oficial

## Regras

1. Toda norma e toda correção precisam de link da fonte oficial, CFP, CRP ou Diário Oficial.
2. Resumo é texto próprio, claro e curto. Não copie texto longo da norma.
3. Sem dado pessoal de profissional, paciente ou candidata. Nada de CPF.
4. Sem travessões no texto visível.
5. Dúvida de caso concreto não entra como regra. A base organiza a norma, quem decide o caso é o CRP da região e a supervisão.

## Formato de norma nova

Copie um arquivo de `data/normas`, ajuste os campos e rode:

```bash
python3 scripts/validar.py
python3 scripts/buscar.py "pergunta do dia a dia"
```

## Revisão

Contribuição de norma passa por revisão de conteúdo antes de entrar. Correção com fonte oficial tem prioridade.
