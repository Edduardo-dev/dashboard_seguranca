# dashboard_seguranca
# Vanguard SOC Dashboard - Compliance ISO 27001

Este projeto é uma ferramenta de **Security Operations Center (SOC)** desenvolvida em Python para automatizar o monitoramento de incidentes e garantir a conformidade com as normas internacionais de segurança da informação.

## Contexto do Projeto
O objetivo desta aplicação é demonstrar a viabilidade técnica de automatizar controles da **ISO 27001 (versão 2022)**, unindo governança de dados à execução técnica de cibersegurança (Blue Team).

### Controles Automatizados:
- **Controle A.8.15 (Logging):** Registro e monitoramento de eventos de segurança.
- **Controle A.8.24 (Gestão de Incidentes):** Detecção de ameaças e resposta automatizada.

## Funcionalidades Principais

- **Painel SOC Interativo:** Visualização em tempo real de vetores de ataque (Brute Force, SQL Injection, etc.) usando gráficos dinâmicos do Plotly.
- **Alertas via Telegram:** Integração com bot para envio de notificações instantâneas ao detectar incidentes críticos (DevSecOps).
- **Gerador de Relatórios GRC:** Exportação automática de relatórios de incidentes em PDF, prontos para auditorias de conformidade.
- **Perfil Profissional Integrado:** Aba de currículo técnico integrada ao sistema para facilitar o acesso de gestores e recrutadores.

## Stack Técnica
- **Linguagem:** Python
- **Interface:** Streamlit (Custom CSS para layout Dark/Vanguard)
- **Análise de Dados:** Pandas & Numpy
- **Visualização:** Plotly Express
- **Documentação:** FPDF (Geração de PDFs)
- **Integração:** Requests (Telegram Bot API)

## Estrutura do Repositório
- `dashboard.py`: Código principal da aplicação.
- `requirements.txt`: Lista de dependências para execução.
- `curriculo.pdf`: Documento completo para download via dashboard.

## Como Executar
1. Clone este repositório:
   ```bash
   git clone https://github.com
   ```
2. Instale as bibliotecas necessárias:
   ```bash
   pip install -r requirements.txt
   ```
3. Inicie a aplicação:
   ```bash
   streamlit run dashboard.py
   ```

---

## Desenvolvedor
**Eduardo Vieira Martins**  
*Estudante de Defesa Cibernética | Blue Team | Python Developer*  
Focado em automação de SOC e Inteligência de Ameaças.

[![LinkedIn](https://shields.io)](https://linkedin.com)
[![GitHub](https://shields.io)](https://github.com)
