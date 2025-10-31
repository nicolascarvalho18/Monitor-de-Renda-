import pandas as pd
from datetime import datetime
import os


CSV_FILE = os.path.join(os.path.dirname(__file__), 'data', 'income_data.csv')
COLUMNS = ['date', 'dividendos', 'youtube', 'freelance', 'clientes']

def get_monthly_data():
    """Coleta os dados de renda do mês atual via input do usuário."""
    print("\n--- Entrada de Dados Mensais ---")
    
    while True:
        date_str = input("Digite a data de referência (ex: 2025-10-01): ")
        try:
          
            datetime.strptime(date_str, '%Y-%m-%d')
            
            if date_str.endswith('-01'):
                break
            else:
                print("A data deve ser o primeiro dia do mês (ex: YYYY-MM-01).")
        except ValueError:
            print("Formato de data inválido. Use YYYY-MM-DD.")

    data = {'date': date_str}
    for col in COLUMNS[1:]:
        while True:
            try:
                
                value = float(input(f"Renda de {col.capitalize()} (R$): ").replace(',', '.'))
                if value < 0:
                    print("O valor não pode ser negativo.")
                    continue
                data[col] = f"{value:.2f}" 
                break
            except ValueError:
                print("Entrada inválida. Digite um número.")
    
    return data

def append_to_csv(new_data):
    """Adiciona os novos dados ao arquivo CSV."""
    try:
      
        df = pd.read_csv(CSV_FILE)
        
      
        if new_data['date'] in df['date'].values:
            print(f"\nERRO: Dados para a data {new_data['date']} já existem no arquivo.")
            return False

        new_df = pd.DataFrame([new_data], columns=COLUMNS)
        
    
        df = pd.concat([df, new_df], ignore_index=True)
        df.to_csv(CSV_FILE, index=False)
        print(f"\nDados de {new_data['date']} adicionados com sucesso ao {CSV_FILE}!")
        return True

    except FileNotFoundError:
       
        new_df = pd.DataFrame([new_data], columns=COLUMNS)
        new_df.to_csv(CSV_FILE, index=False)
        print(f"\nArquivo {CSV_FILE} criado e dados de {new_data['date']} adicionados com sucesso!")
        return True
    except Exception as e:
        print(f"\nOcorreu um erro ao manipular o CSV: {e}")
        return False

def main():
    """Função principal para execução do script."""
    print("--- Monitor de Renda: Entrada de Dados ---")
    
    
    try:
        df = pd.read_csv(CSV_FILE)
        if not df.empty:
            print("\nÚltimos dados registrados:")
           
            print(df.tail(3).astype(str).to_markdown(index=False))
    except FileNotFoundError:
        print("\nNenhum dado encontrado. O arquivo CSV será criado.")
    except Exception as e:
        print(f"\nErro ao ler o CSV: {e}")

 
    new_data = get_monthly_data()
    append_to_csv(new_data)

if __name__ == "__main__":
    main()
