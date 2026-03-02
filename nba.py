import pandas as pd
import sys
import os

# 1. CONFIGURAÇÃO DE AMBIENTE
sys.stdout.reconfigure(encoding='utf-8')

# 2. GESTÃO DE CAMINHOS
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
caminho_dados = os.path.join(BASE_DIR, "data", "nba_stats.xls")

try:
    if not os.path.exists(caminho_dados):
        raise FileNotFoundError(f"Arquivo não encontrado em: {caminho_dados}")

    with open(caminho_dados, 'r', encoding='utf-8', errors='ignore') as f:
        tabelas = pd.read_html(f)
    
    df_completo = tabelas[0]
    
    # Limpeza básica
    if 'FG%' in df_completo.columns:
        df_completo = df_completo.drop(columns=['FG%'])

    print("\n" + "="*40)
    print("🏀 ANALISADOR DE PERFORMANCE (LAST 10) 🏀")
    print("="*40)

    while True:
        busca = input("\n🔎 Nome do jogador (ou 'sair'): ").strip()
        
        if busca.lower() == 'sair':
            break
            
        # Filtra todas as participações do jogador
        jogador_stats = df_completo[df_completo['Player'].str.contains(busca, case=False, na=False)]

        if not jogador_stats.empty:
            # PEGA OS ÚLTIMOS 10 JOGOS
            # Se ele tiver menos de 10, o tail pega todos os disponíveis
            ultimos_10 = jogador_stats.tail(10)
            
            # CALCULANDO MÉDIAS RECENTES
            media_pts = ultimos_10['PTS'].mean()
            media_ast = ultimos_10['AST'].mean()
            media_trb = ultimos_10['TRB'].mean()
            aprov_3p = ultimos_10['3P%'].mean()

            print(f"\n📊 RESUMO DOS ÚLTIMOS {len(ultimos_10)} JOGOS:")
            print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
            print(f"👤 Jogador: {ultimos_10['Player'].iloc[-1]}")
            print(f"🏀 Pontos: {media_pts:.1f}")
            print(f"🎩 Assist: {media_ast:.1f}")
            print(f"💪 Rebotes: {media_trb:.1f}")
            print(f"🎯 3P%:    {aprov_3p:.1f}%")
            print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

            # Exibe a tabela detalhada dos 10 jogos
            colunas_view = ['Player', 'Team', 'PTS', 'AST', 'TRB', '3P%']
            print("\n📅 Histórico Recente:")
            print(ultimos_10[colunas_view].to_string(index=False))
        else:
            print(f"\n❌ Jogador '{busca}' não encontrado.")

except Exception as e:
    print(f"\n⚠️ Erro: {e}")