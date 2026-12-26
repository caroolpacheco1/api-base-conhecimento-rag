# Runbook: Diagnóstico de Queda de Rede

## Sintomas
- Perda intermitente de pacotes ou latência elevada.
- Falha ao autenticar em serviços internos.

## Passos de triagem
1. Validar o cabo/ligação física e o estado do adaptador.
2. Testar resolução DNS e conectividade com o gateway.
3. Verificar certificados TLS e hora do sistema.
4. Registar o código de erro e escalar para N2 se persistir.
