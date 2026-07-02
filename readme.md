
## 📚 Sobre

 Um pequeno projeto sobre encurtador de url para reescrever SQL puro após um tempo enquanto treino a arquitetura de um encurtador de url.

 **Tecnologias: Python, docker e postgres**

 obs: Escolhi postgres por gosto, mas para um banco com urls escaláveis é preferivel algo como o cassandra.

O sistema foi feito com base62 para ofuscação e secrets para deixar mais seguro. Inicialmente fiz com hashid, mas mudei de ideia na hora. Também tem um 
```
 except psycopg2.errors.UniqueViolation:
    connection.rollback() 
    return insert_url(original_url)
``` 

com unique na table para evitar colisão de hash.

Como o hash aleatório é elevado a 8, o banco suporta **218.340.105.584.896 (trilhões)** de combinações para urls diferentes

Se considerarmos 1000 RPS, o sistema demoraria cerca de 6 anos para atingir todas as combinações possíveis

218.340.105.584.896 / 1000 / 64 / 64 / 24 / 365 = 6.923...

Porém, também se considerarmos o paradoxo do aniversário, seria cerca de 50% de chance de haver uma colisão de hash  caso atinja o número da raiz quadrada do número total de combianções.

$$\sqrt{218.340.105.584.896} \approx 14.776.336 \text{ (cerca de 14,7 milhões de URLs)}$$


E considerando 1000 RPS, isso daria 86.400.000 de links por dia se o RPS for constante, seria 14.776.336 % 86.400.000 = 0,17. Algo como 17% de um dia para atingir o limite. Ao passarmos para a unidade de tempo:

 horas: $0,171 \times 24 \text{ horas} \approx \mathbf{4,1 \text{ horas}}$
  minutos: $0,1 \text{ horas} \times 60 \text{ minutos} \approx \mathbf{6 \text{ minutos}}$

  Isso seria bem ruim, então teriamos que melhorar isso e aumentar o min_lenght da shorted_url. Mas não é o caso deste projeto, o objetivo dele é apenas fazer um encurtador

---

### Formas de Rodar o Projeto


#### 🛠️ Configuração do Ambiente 

Recomendo a utilização de um ambiente virtual - venv. 

### Como configurar passo a passo:

1. **Criar o ambiente virtual:**
   No terminal, na raiz do projeto, execute o comando correspondente ao seu sistema operacional:
   * **Windows:**
     ```bash
     python -m venv venv
     ```
   * **Linux / macOS:**
     ```bash
     python3 -m venv venv
     ```

2. **Ativar o ambiente virtual:**
   * **Windows (Prompt de Comando - CMD):**
     ```cmd
     venv\Scripts\activate.bat
     ```
   * **Windows (PowerShell):**
     ```powershell
     .\venv\Scripts\activate.ps1
     ```
   * **Linux / macOS:**
     ```bash
     source venv/bin/activate
     ```
   *(Você saberá que o ambiente está ativo quando o prefixo `(venv)` aparecer no início da linha do seu terminal).*

3. **Instalar as dependências:**
   Com o `venv` devidamente ativo, instale todos os pacotes necessários utilizando o comando:
   ```bash
   python -m pip install -r requirements.txt
   ```

   
**Sempre lembre de rodar os arquivos python com o ambiente virtual, e se atente ao compilador, caso tenha mais de 1.**

Você pode conferir qual compilador está utilizando: `` python -c "import sys; print(sys.executable)" ``





