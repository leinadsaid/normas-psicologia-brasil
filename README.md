# Normas da Psicologia Brasil

Base aberta e organizada das normas que regem a Psicologia no Brasil, para consulta fácil por profissionais, clínicas, sistemas e agentes de IA.

Mantido pela Leinad IT, com validação de uso real na ClínCare e na Psi Pro AMC.

## Para que serve

A dúvida difícil da psicóloga raramente é decorar o número da resolução. É saber o que fazer com envolvimento pessoal, sigilo, documento para escola, atendimento online e guarda de prontuário sem errar ética.

Este repositório organiza a norma oficial para responder essa dúvida com:

- número, ano, órgão e tema da norma
- situação vigente ou revogada, com histórico de revogação
- resumo claro do que a norma regula e dos pontos principais
- perguntas do dia a dia ligadas à norma certa, com sinônimos
- link da fonte oficial e data da última conferência

## Aviso importante

Este repositório é consulta organizada da norma oficial. Não é parecer jurídico, não é supervisão clínica e não substitui o Conselho Regional de Psicologia da sua região.

Dúvida de caso concreto vai para o CRP da região e para supervisão. Sempre confira a versão vigente na fonte oficial linkada em cada norma.

## API pública

Consulta hospedada pela Leinad IT em https://normas.leinadit.com/v1/saude

Exemplo de busca: https://normas.leinadit.com/v1/busca?q=envolvimento%20pessoal

## Como usar

Buscar na base local, sem instalar nada além do Python 3:

```bash
python3 scripts/buscar.py "envolvimento pessoal"
python3 scripts/buscar.py "posso atender online paciente de outro estado"
python3 scripts/buscar.py "quanto tempo guardo prontuário"
```

Validar a base:

```bash
python3 scripts/validar.py
```

## Estrutura

- `data/normas` com um arquivo JSON por norma
- `data/temas` com temas do dia a dia ligados às normas, como envolvimento pessoal
- `data/indice.json` com o índice gerado da base
- `docs/fontes-e-processo.md` com origem dos dados e processo de atualização
- `docs/modelo-aberto-e-pago.md` com o que é aberto e o que é serviço hospedado
- `api/openapi.yaml` com o desenho da API de consulta
- `mcp/ferramentas.md` com as ferramentas para agentes de IA
- `scripts/buscar.py` e `scripts/validar.py` para uso local

## Normas da base atual

1. Resolução CFP 010/2005, Código de Ética Profissional do Psicólogo
2. Resolução CFP 01/2009, registro documental e prontuário
3. Resolução CFP 06/2019, documentos psicológicos
4. Resolução CFP 09/2024, serviços mediados por tecnologias digitais
5. Resolução CFP 31/2022, avaliação psicológica e SATEPSI
6. Resolução CFP 13/2022, diretrizes e deveres na psicoterapia
7. Resolução CFP 11/2019, Código de Processamento Disciplinar
8. Tabela de Referência Nacional de Honorários CFP e Fenapsi
9. Resolução CFP 11/2018, revogada pela 09/2024, mantida no histórico
10. Resolução CFP 04/2020, revogada pela 09/2024, mantida no histórico
11. Lei 4.119/1962, formação e profissão de Psicólogo
12. Lei 5.766/1971, Conselhos Federal e Regionais de Psicologia
13. Lei 12.514/2011, anuidades dos conselhos profissionais

Temas do dia a dia: envolvimento pessoal, anuidade e inadimplência no CRP, diferença entre psicólogo, terapeuta e psicanalista.

## Como contribuir

Tema faltando, sinônimo do dia a dia, norma nova ou erro de vigência são bem-vindos. Veja `CONTRIBUTING.md`.

Toda contribuição precisa da fonte oficial. Sem fonte, não entra.

## Licença

Código sob licença MIT, veja `LICENSE`.

A organização, os resumos e os temas são da Leinad IT sob Creative Commons Atribuição 4.0. O texto oficial das normas é público e pertence aos órgãos emissores, sempre linkados como fonte.

## Serviço hospedado

A base e o código são abertos. O serviço hospedado da Leinad IT oferece busca por sentido sempre atualizada, alerta de mudança de norma, equipe de clínica, verificação de registro de profissionais autorizados, chave de API com suporte e módulo para ClínCare e Psi Pro.

Detalhes em `docs/modelo-aberto-e-pago.md`.
