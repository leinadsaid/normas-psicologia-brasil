# Ferramentas MCP para agentes de IA

Servidor MCP para agente consultar a base citando fonte oficial.

## buscar_norma

Entrada: pergunta em linguagem comum.
Saída: tema correspondente, resposta clara, normas, artigos, vigência e fonte oficial.
Exemplo: envolvimento pessoal com paciente.

## detalhar_norma

Entrada: identificador da norma, por exemplo cfp-09-2024.
Saída: título, órgão, tema, situação, resumo, pontos principais, revogações e fonte oficial.

## verificar_vigencia

Entrada: identificador ou número e ano da norma.
Saída: vigente ou revogada, desde quando, revogada por qual norma e data da última conferência.

## verificar_profissional_autorizado

Entrada: CRP com região e número.
Saída: apenas para profissional autorizado cadastrado no serviço hospedado, situação conferida e validade da conferência. Fora da base autorizada, recusa explicada. Nunca consulta nem replica o Cadastro Nacional.

## Regra de resposta do agente

Toda resposta cita norma, artigo quando conhecido, vigência e fonte oficial. Sem correspondência na base, o agente diz que não achou na base e sugere consultar o CRP da região, sem inventar norma.
