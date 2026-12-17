# PyThreatLab

## 1. Sobre o projeto

Este repositório tem como objetivo explorar e compreender conceitos relacionados à cibersegurança, com foco no estudo do funcionamento de ameaças como Keyloggers e Ransomwares.

O projeto foi desenvolvido utilizando Python e busca demonstrar, por meio de simulações em ambientes controlados, como essas ameaças funcionam, quais mecanismos utilizam e quais conceitos técnicos estão envolvidos em sua implementação.

Além disso, o desenvolvimento tem como finalidade aprofundar conhecimentos em programação Python, manipulação de arquivos, bibliotecas e conceitos de segurança da informação.

---
## 2. Funcionalidades
### 2.1. Keylogger
Um Keylogger é um tipo de software utilizado para registrar eventos de teclado, podendo capturar as informações digitadas pelo usuário.

Neste projeto, foram desenvolvidas duas implementações utilizando Python:

* **keylogger.pyw:** realiza a captura de eventos de teclado e armazena os registros em um arquivo de texto, sem a necessidade de manter uma janela de terminal aberta.

* **keylogger_email.py:** realiza a captura de eventos de teclado e encaminha os registros por e-mail para fins de demonstração em ambiente controlado.

### 2.2. Ransomware
Ransomware é um tipo de software malicioso que utiliza mecanismos de criptografia para restringir o acesso a arquivos, geralmente exigindo um pagamento para sua recuperação.

Neste projeto, foi desenvolvida uma simulação desse comportamento utilizando arquivos de teste:

* **Ransomware.py:** criptografa os arquivos, gera um arquivo com a chave de descriptografia(.key) e cria um arquivo com uma mensagem de resgate.

* **descriptografar.py:** utiliza a chave de descriptografia para recuperar os arquivos que foram criptografados pelo script Ransomware.py.

---
## 3. Tecnologias utilizadas

**Python:** linguagem de programação utilizada no desenvolvimento do projeto.

- **cryptography.fernet:** fornece recursos de criptografia simétrica por meio da classe Fernet.

- **os:** permite interagir com o sistema operacional, incluindo operações relacionadas a arquivos e diretórios.

- **Pynput:** biblioteca utilizada para monitorar e registrar eventos de teclado em testes controlados.

- **Smtplib:** módulo utilizado para comunicação com servidores de e-mail via SMTP.

- **Email.mime.text:** utilizado para estruturar mensagens de e-mail em formato de texto.

- **Threading (Timer):** utilizado para executar tarefas em intervalos de tempo.

- **Git e GitHub:** utilizados para versionamento e hospedagem do projeto.
---

## 4. Instalação das dependências

Para instalar as bibliotecas necessárias para executar o projeto, utilize o comando:

```bash
    pip install -r requirements.txt
```

---
## 5. Estrutura do projeto

Abaixo está a organização dos diretórios e arquivos do projeto:

```text
PyThreatLab/
│
├── Keylogger/
│   ├── keylogger.pyw
│   └── keylogger_email.py
│
├── Ransomware/
│   ├── Ransomware.py
│   ├── descriptografar.py
│   ├── resgate.txt
│   └── test_file/
│
├── screenshots/
│   ├── arquivos_gerado.png
│   ├── dados_criptografados.png
│   ├── dados_descriptografado.png
│   ├── dados_fictios_originais.png
│   ├── keylogger_no_email.png
│   ├── menssagem_resgate.png
│   ├── resultado_keylogger_email.png
│   ├── resultado_keylogger_log.png
│   ├── senhas_criptografadas.png
│   ├── senhas_descriptografadas.png
│   └── senhas_ficticias_originais.png
│   
│
├── .gitignore
├── README.md
└── requirements.txt
```
---
## 6. Funcionamento técnico

### 6.1. Keylogger
#### 6.1.1. keylogger.pyw

A implementação começa com a definição de um conjunto contendo teclas modificadoras, como Shift, Ctrl e Alt, que são desconsideradas no tratamento dos eventos.

Em seguida, foi criada a função **on_press(key)**, responsável por receber os eventos de teclado. Dentro dela, é utilizado um bloco try para tratar teclas comuns e um bloco except para lidar com as teclas especiais, que são identificadas e representadas manualmente por meio de estruturas condicionais.

Por fim, foi utilizado o **keyboard.Listener**, responsável por acompanhar os eventos de teclado e acionar a função definida durante sua execução.

#### 6.1.2 keylogger_email.py

A segunda implementação utiliza uma estrutura semelhante à primeira, mas acrescenta recursos relacionados à comunicação por e-mail.

Para isso, foram utilizadas as bibliotecas **smtplib** e **email.mime.text**, responsáveis, respectivamente, pela comunicação com servidores **SMTP** e pela estruturação de mensagens de e-mail.

Também foi utilizada a biblioteca **threading**, por meio da classe **Timer**, para estudar a execução de tarefas após intervalos determinados.

Durante o desenvolvimento, foram aplicados conceitos de variáveis globais, funções, tratamento de exceções, manipulação de strings e comunicação entre aplicações e serviços externos.

### 6.2 Ransomare
### 6.2.1. Ransomware.py
A implementação utiliza a biblioteca **cryptography**, por meio do recurso **Fernet**, para estudar conceitos de criptografia simétrica e gerenciamento de chaves.

O código foi estruturado em funções, cada uma com uma responsabilidade específica, como geração e carregamento de chaves, manipulação de arquivos e identificação de arquivos utilizados nos testes.

Também foram utilizados recursos do módulo **os**, especialmente para trabalhar com diretórios e caminhos de arquivos.

Além disso, foram aplicados conceitos de manipulação de arquivos em diferentes modos, estruturas de repetição, condicionais e organização do programa por meio de funções.

Por fim, a função principal **main()** centraliza a organização da aplicação, enquanto a estrutura **if __name__ == "__main__** define o ponto de entrada do programa.

### 6.2.2. descriptografar.py

A implementação utiliza novamente as bibliotecas **cryptography** e **os**, já apresentadas no script anterior.

O código foi organizado em funções, incluindo o carregamento da chave, o tratamento dos arquivos e a identificação dos arquivos utilizados nos testes.

Também foram aplicados conceitos de manipulação de arquivos em formato binário, estruturas de repetição, condicionais e organização do código por meio de funções.

Assim como na implementação anterior, foi utilizada uma função principal **(main())**, responsável por organizar a execução do programa, além da estrutura **if `__name__` == "`__main__`"**, que define seu ponto de entrada.

---
## 7. Demonstração
### 7.1. Keylogger
**Registro local:**

![Registro local](/screenshots/resultado_keylogger_log.png)

**Recebimento do e-mail:**

![Caixa de entrada](/screenshots/keylogger_no_email.png)

**Visualisação de menssagem recebida:**

![Menssagem recebida](/screenshots/resultado_keylogger_email.png)

### 7.2. Ransomware
**Arquivos originais:**

![Dados originais](/screenshots/dados_ficticios_oricginais.png)

![Senhas originais](/screenshots/senhas_ficticias_originais.png)

**Geração dos arquivos de chave e mensagem de resgate:**

![Geracao arquivos](/screenshots/arquivos_gerados.png)

**Menssagem de resgate:**

![Menssagem resgate](/screenshots/menssagem_resgate.png)

**Arquivo criptografado:**

![Dados criptografado](/screenshots/dados_criptografados.png)

![Senhas criptografadas](/screenshots/senhas_criptografadas.png)

**Resultado da descriptografia:**

![Dados descriptografados](/screenshots/dados_descriptografados.png)

![Senhas descriptografadas](/screenshots/senhas_descriptografadas.png)

---
## 8. Conhecimentos aplicados

Durante o desenvolvimento do projeto, foram aplicados e aprofundados conhecimentos relacionados à programação Python e à segurança da informação, incluindo:

* **Lógica de programação:** utilização de estruturas condicionais, estruturas de repetição e organização do fluxo de execução.

* **Funções e modularização:** divisão do código em funções com responsabilidades específicas, facilitando a organização e a manutenção.

* **Manipulação de arquivos e diretórios:** leitura, escrita e identificação de arquivos utilizando recursos do Python.

* **Tratamento de exceções:** utilização de estruturas try e except para lidar com situações inesperadas durante a execução.

* **Bibliotecas e módulos:** utilização de bibliotecas externas e módulos da biblioteca padrão do Python.

* **Criptografia simétrica:** aplicação de conceitos de geração, armazenamento e utilização de chaves para criptografia e descriptografia.

* **Eventos de teclado:** estudo da captura e do tratamento de eventos por meio da biblioteca Pynput.

* **Comunicação via SMTP:** utilização de recursos para envio de mensagens por e-mail.

* **Segurança da informação:** compreensão do funcionamento de ameaças como Keyloggers e Ransomwares, além da importância de ambientes controlados para testes e estudos.

O desenvolvimento do projeto também contribuiu para aprimorar a capacidade de resolver problemas, interpretar códigos, pesquisar soluções e compreender melhor a aplicação prática dos conceitos estudados.

## 9. Aviso de segurança

Este projeto foi desenvolvido exclusivamente para fins educacionais e de estudo, com o objetivo de compreender o funcionamento de determinadas ameaças digitais e os conceitos técnicos envolvidos em sua implementação.

As simulações devem ser executadas somente em ambientes controlados, utilizando arquivos de teste e sistemas próprios ou com autorização explícita.

O uso indevido dos códigos, especialmente para capturar informações de terceiros ou restringir o acesso a arquivos sem autorização, não é incentivado nem autorizado pelo propósito deste projeto.

O autor não se responsabiliza por danos ou consequências decorrentes do uso inadequado dos códigos disponibilizados neste repositório.

*Relatório técnico desenvolvido por **Ícaro Monteiro Fischer**.
 
Conecte-se comigo no [LinkedIn](https://www.linkedin.com/in/ícaro-monteiro-fischer-b61966395 ).
