import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
import random
from fpdf import FPDF
import base64

# 1. Configuração da Página
st.set_page_config(page_title="Analista SOC - ISO 27001", layout="wide", page_icon="🛡️")

# --- FUNÇÕES DE APOIO ---
@st.cache_data
def load_data():
    hoje = datetime.now()
    dados = []
    tipos = ['Brute Force', 'SSH Attack', 'Unauthorized Login', 'SQL Injection Attempt']
    ips = ['192.168.1.45', '45.128.2.10', '10.0.0.5', '172.16.254.1']
    for i in range(12):
        horario = hoje - timedelta(hours=i)
        dados.append({
            'Horário': horario.strftime("%d/%m/%Y %H:%M"),
            'Tentativas': random.randint(5, 50),
            'Tipo': random.choice(tipos),
            'Origem': random.choice(ips),
            'Severidade': random.choice(['Média', 'Alta', 'Crítica'])
        })
    return pd.DataFrame(dados)

def gerar_pdf(dataframe):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(190, 10, "Relatorio de Incidente de Seguranca - ISO 27001", ln=True, align="C")
    pdf.set_font("Arial", "", 10)
    pdf.cell(190, 10, f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}", ln=True, align="C")
    pdf.ln(10)
    pdf.set_font("Arial", "B", 12)
    pdf.cell(100, 10, "1. Resumo Executivo:")
    pdf.ln(7)
    pdf.set_font("Arial", "", 11)
    total_tentativas = dataframe['Tentativas'].sum()
    pdf.multi_cell(180, 7, f"Durante o periodo analisado, foram detectadas {total_tentativas} tentativas de acesso indevido.")
    pdf.ln(5)
    pdf.set_font("Arial", "B", 10)
    pdf.cell(45, 10, "Horario", 1)
    pdf.cell(55, 10, "Tipo", 1)
    pdf.cell(30, 10, "Tentativas", 1)
    pdf.cell(45, 10, "Origem (IP)", 1)
    pdf.ln()
    pdf.set_font("Arial", "", 9)
    for i, row in dataframe.iterrows():
        pdf.cell(45, 10, str(row['Horário']), 1)
        pdf.cell(55, 10, str(row['Tipo']), 1)
        pdf.cell(30, 10, str(row['Tentativas']), 1)
        pdf.cell(45, 10, str(row['Origem']), 1)
        pdf.ln()
    return pdf.output(dest='S').encode('latin-1')

# --- ABAS ---
tab_dashboard, tab_perfil, tab_curriculo = st.tabs([
    " Dashboard de Incidentes", 
    " Perfil do Analista", 
    " Currículo Profissional"
])

with tab_dashboard:
    st.title(" Painel de Controle de Incidentes - Vanguard")
    st.markdown(f"**Relatório de Conformidade:** ISO 27001 (Controles A.8.15 e A.8.24)")

    df = load_data()

    # Métricas
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Ano Fiscal", datetime.now().year)
    with col2:
        st.metric("Alertas Críticos (Hoje)", df[df['Severidade'] == 'Crítica'].shape[0])
    with col3:
        st.metric("Total de Logs Processados", df['Tentativas'].sum())
    with col4:
        st.status("Sistema de Auditoria Ativo", state="complete")

    st.divider()

    # Visualização
    col_left, col_right = st.columns([2, 1])
    with col_left:
        st.subheader(" Linha do Tempo de Eventos")
        fig_line = px.area(df, x='Horário', y='Tentativas', color_discrete_sequence=['#ff4b4b'])
        st.plotly_chart(fig_line, use_container_width=True)
    with col_right:
        st.subheader(" Vetores de Ataque")
        fig_pie = px.pie(df, names='Tipo', values='Tentativas', hole=0.5)
        st.plotly_chart(fig_pie, use_container_width=True)

    # Tabela
    st.subheader(" Logs Detalhados para Auditoria")
    st.dataframe(df.style.highlight_max(axis=0, subset=['Tentativas'], color='#222'), use_container_width=True)

    # Exportação
    st.divider()
    if st.button("Gerar Relatório PDF Oficial"):
        pdf_bytes = gerar_pdf(df)
        st.download_button(label=" Baixar Relatório", data=pdf_bytes, file_name="Relatorio_ISO27001.pdf", mime="application/pdf")

with tab_perfil:
    st.header(" Perfil do Analista")
    c1, c2 = st.columns([1, 2])
    with c1:
        try:
            st.image("minhafoto2.jpg", width=250)
        except:
            st.info("")
    with c2:
        st.subheader("Eduardo Vieira Martins")
        st.write(" **Analista de Cibersegurança em Formação (3º Semestre)**")
        st.write(" Foco: Blue Team | DevSecOps | Governança (ISO 27001)")
        
        st.markdown("""
        **Resumo Profissional:**
        Atualmente focado em avançar na área de Cibersegurança, unindo habilidades técnicas em **Python** 
        e **DevSecOps** com frameworks de governança internacional. Experiência no desenvolvimento 
        de ferramentas de automação para monitoramento de ativos e resposta a incidentes.
        """)
        
        # Badges de Competências
        st.write("**Stack Técnica:**")
        st.code("""
Cibersegurança | DevSecOps | Full-Stack Python
Cyber Threat Intelligence | Banco de Dados Oracle
SQL | (Blue Team / SOC / CTI) | Linux
""")
        st.write(" Ananindeua – PA")
        # Links Úteis
        col_link1, col_link2, col_link3 = st.columns(3)
        with col_link1:
            st.link_button("🌐 LinkedIn", "https://linkedin.com/in/eduardo-vieira-56112b230/")
        with col_link2:
            st.link_button("💻 GitHub", "https://github.com/Edduardo-dev")
        with col_link3:
            st.link_button("📂 Portfólio em Construção", "")
    
# Curriculo
with tab_curriculo:
    # 1. CSS para manter o padrão Vanguard/Dark
    st.markdown("""
        <style>
        .soc-card {
            background-color: #161b22;
            border: 1px solid #30363d;
            border-radius: 10px;
            padding: 15px;
            margin-bottom: 10px;
        }
        .stat-value {
            font-size: 20px;
            font-weight: bold;
            color: #00FFC8;
            margin: 0;
        }
        .stat-label {
            font-size: 10px;
            color: #8b949e;
            text-transform: uppercase;
            margin-bottom: 5px;
        }
        .cv-section-title {
            color: #58a6ff;
            font-size: 18px;
            font-weight: bold;
            border-bottom: 1px solid #30363d;
            margin-bottom: 10px;
            padding-bottom: 5px;
        }
        </style>
    """, unsafe_allow_html=True)

    # 2. Layout: Foto (Esquerda) | Painel SOC e Dados (Direita)
    col_foto, col_info = st.columns([1, 2.5]) # Aumentamos o espaço da direita

    with col_foto:
        try:
            st.image("minhafoto2.jpg", use_container_width=True)
        except:
            st.warning("minhafoto2.jpg")
        
        st.markdown("### Eduardo Martins")
        st.caption("Estudante de Cibersegurança")
        
        # Botão de Download logo abaixo da foto
        try:
            with open("Curriculo.pdf", "rb") as f:
                st.download_button("📥 Baixar PDF", f, "Curriculo_Eduardo.pdf", use_container_width=True)
        except:
            st.caption("Arquivo 'curriculo.pdf' não encontrado.")

    with col_info:
        st.markdown("###  Vanguard EASM - Live Monitoring")
        
        # Grid de métricas superiores
        m1, m2, m3 = st.columns(3)
        with m1:
            st.markdown("<div class='soc-card'><p class='stat-label'>Total Ativos</p><p class='stat-value'>128</p></div>", unsafe_allow_html=True)
        with m2:
            st.markdown("<div class='soc-card'><p class='stat-label'>Expostos</p><p class='stat-value' style='color:#FF4B4B'>32</p></div>", unsafe_allow_html=True)
        with m3:
            st.markdown("<div class='soc-card'><p class='stat-label'>Risco</p><p class='stat-value' style='color:#FFA500'>72/100</p></div>", unsafe_allow_html=True)

        # Painel de Ativos Recentes estilo Tabela
        st.markdown("""
            <div class='soc-card'>
                <p class='stat-label'>Ativos Recentes na Superfície de Ataque</p>
                <div style='font-size: 12px;'>
                    <hr style='margin: 8px 0; border-color: #30363d;'>
                    🌐 api.vanguard.com <span style='float:right' class='status-tag'>🔴 CRÍTICO</span><br>
                    <hr style='margin: 8px 0; border-color: #30363d;'>
                    🖥️ 203.0.113.45 <span style='float:right' class='status-tag'>🟢 ATIVO</span><br>
                    <hr style='margin: 8px 0; border-color: #30363d;'>
                    🔐 app.vanguard.com <span style='float:right' class='status-tag'>🟡 ATENÇÃO</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        st.info("💡 Este painel simula a gestão de superfície de ataque conforme ISO 27001.")

        # Experiência e Formação
        st.markdown("<div class='cv-section-title'> Experiência Profissional</div>", unsafe_allow_html=True)
        st.markdown("""
        **TV Record Belém** (Atual) - *Almoxarife Técnico / Operador de Mídia/Editor de Pós-Produção*    
        """)

        st.markdown("<div class='cv-section-title'> Formação e Certificações</div>", unsafe_allow_html=True)
        st.write("• **Defesa Cibernética** (3º Semestre) - Faci Wyden")
        st.write("• **Google Cybersecurity** | **Cisco Python Essentials**")
        
        # Ativos Recentes (Simulando seus projetos)
        st.markdown("""
            <div class='soc-card'>
                <p class='stat-label'>Projetos em Monitoramento</p>
                <div style='font-size: 12px; color: #adbac7;'>
                    🛡️ Dashboard ISO 27001 <span style='float:right; color:#00FFC8;'>● CONCLUÍDO</span><br>
                    🤖 Automação Telegram Bot <span style='float:right; color:#00FFC8;'>● ATIVO</span><br>
                    📊 Relatórios GRC Automatizados <span style='float:right; color:#00FFC8;'>● ATIVO</span>
                </div>
            </div>
        """, unsafe_allow_html=True)


    
    # Botão de Download do PDF Real
    try:
        with open("Curriculo Eduardo Martins.pdf", "rb") as f:
            st.download_button(" Baixar Currículo em PDF", f, "Curriculo_Eduardo_Martins.pdf", "application/pdf")
    except:
        st.caption("Curriculo Eduardo Martins.pdf")

    col_exp, col_edu = st.columns(2)

    with col_exp:
        st.subheader(" Experiência Recente")
        st.markdown("""
        **TV Record Belém** (05/2024 – Atual)
        *Almoxarife Técnico / Operador de Mídia Audiovisual /Editor de Pós Produção*
        - Gestão de ativos técnicos e apoio à infraestrutura.

        **ServSatt / Tech Lan (SKY)**
        - Suporte técnico em infraestrutura de redes e coordenação de equipes.
        """)

        st.subheader(" Competências Técnicas")
        st.write("• Blue Team / SOC / CTI (MITRE ATT&CK)")
        st.write("• Redes: IP, DNS, DHCP, VLAN, NAT")
        st.write("• Bancos de Dados: Oracle e SQL Seguro")
        st.write("• Python para Automação")

    with col_edu:
        st.subheader(" Formação")
        st.markdown("""
        - **Defesa Cibernética** – Faci Wyden (Cursando)
        - **FullStack Python** – Mate Academy (Cursando)
        - **Google Cybersecurity Professional Certificate** - Cousera (Concluído) 
        - **Hacker Ético** - Cisco Networking Academy (Concluído)
        - **Análise de Dados** – Provi (Cursando)
        """)

        st.subheader(" Certificações Google/Cisco")
        st.write("✅ Python Essentials 1 (Cisco)")
        st.write("✅ Foundations of Cybersecurity (Google)")
        st.write("✅ Security Operations Fundamentals (Google)")
        st.write("✅ Database Design (Oracle Academy)")

    st.divider()
    st.info(" Preparação Atual: Cisco CyberOps Associate e CompTIA Security+")
   