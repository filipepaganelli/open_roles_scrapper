from selenium import webdriver
from selenium.webdriver.edge.service import Service
from bs4 import BeautifulSoup
import pandas as pd
import time

def extrair_dados_leapfrog():
    url = "https://leapfrog.works/leapfrog-100/2025"
    
    print("Iniciando o navegador Edge e acessando o site...")
    
    options = webdriver.EdgeOptions()
    # options.add_argument("--headless") # Tem que ficar comentado, precisamos ver a tela para logar!
    
    # ==========================================================
    # 1. Remove a faixa "controlado por software automatizado"
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    
    # 2. Desativa a flag interna do navegador que denuncia o robô
    options.add_argument("--disable-blink-features=AutomationControlled")
    # ==========================================================

    driver = webdriver.Edge(service=Service("msedgedriver.exe"), options=options)
    driver.get(url)
    
    # ====================================================
    # O PULO DO GATO: Pausar o script para você fazer login
    # ====================================================
    print("\n" + "="*50)
    print("🛑 PAUSA PARA LOGIN 🛑")
    print("1. Vá para a janela do Edge que o robô acabou de abrir.")
    print("2. Faça o login na sua conta (Google, LinkedIn, e-mail, etc).")
    print("3. Depois que estiver logado e vendo a lista completa das empresas, volte aqui no terminal.")
    print("="*50 + "\n")
    
    # O comando input() faz o Python congelar e esperar você apertar a tecla ENTER no teclado
    input("👉 Quando estiver tudo pronto lá no navegador, aperte ENTER aqui para continuar... ")
    
    print("\nIniciando a rolagem da página. Não feche o navegador...")
    # O robô vai dar 15 "rolagens" para baixo, esperando 1 segundo entre cada uma
    for i in range(15):
        driver.execute_script("window.scrollBy(0, 800);")
        time.sleep(1)
    
    # Dá uma última pausa de segurança para garantir que tudo renderizou
    time.sleep(2)
    
    print("Extraindo os dados...")
    html = driver.page_source
    soup = BeautifulSoup(html, "html.parser")
    
    driver.quit()
    
    dados = []
    linhas = soup.find_all("button", class_=lambda c: c and "items-center" in c and "cursor-pointer" in c)
    
    for linha in linhas:
        colunas = linha.find_all("div", recursive=False)
        
        if len(colunas) >= 5:
            posicao = colunas[0].text.strip()
            
            if not posicao.isdigit():
                continue
            
            coluna_empresa = colunas[1]
            tag_link = coluna_empresa.find("a")
            
            if tag_link:
                empresa = tag_link.text.strip()
                link = tag_link.get("href")
            else:
                empresa = coluna_empresa.text.strip()
                link = "Sem link"
                
            setor = colunas[2].text.strip()
            sede = colunas[3].text.strip()
            vagas = colunas[4].text.strip()
            
            dados.append({
                "Posição": int(posicao),
                "Empresa": empresa,
                "Link da Empresa": link,
                "Setor": setor,
                "Sede": sede,
                "Vagas": vagas
            })
            
    if not dados:
        print("Aviso: Nenhum dado extraído.")
        return

    df = pd.DataFrame(dados)
    df = df.drop_duplicates(subset=['Posição'])
    
    nome_arquivo = "leapfrog_100_vagas_edge.xlsx"
    df.to_excel(nome_arquivo, index=False)
    
    print(f"\nSucesso! {len(df)} empresas foram extraídas.")
    print(f"Arquivo salvo como: {nome_arquivo}")

if __name__ == "__main__":
    extrair_dados_leapfrog()