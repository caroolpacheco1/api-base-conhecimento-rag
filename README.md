# API de Base de Conhecimento (RAG/Busca)

Protótipo de indexação e consulta de runbooks técnicos em Python com citação da fonte (`arquivo#bloco`), pensado para acelerar triagens de suporte N1/N2/N3.

## Contexto
Em equipas de suporte, a resposta correta existe mas costuma estar dispersa em documentos. Esta base separa a indexação/recuperação por relevância textual de trechos verificáveis.

## Estrutura
- `docs/runbook_rede.md`: procedimento fictício de diagnóstico de rede.
- `src/busca_runbooks.py`: indexador e função `buscar()` com pontuação e citação de origem.

## Como executar
```bash
python src/busca_runbooks.py
