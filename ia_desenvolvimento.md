# Guia Prático: Instalando o OpenCode no Windows e Rodando Modelos Gratuitos

O **OpenCode** é um agente de programação de código aberto (*open-source*) que roda direto no terminal do Windows ou como aplicativo desktop. Ele permite criar arquivos, editar projetos inteiros, rodar comandos e revisar código sem prender você a uma única empresa de IA.

---

## 1. Como Instalar o OpenCode no Windows

Escolha uma das opções abaixo para instalar no seu computador:

### Opção 1: Via Gerenciador de Pacotes (PowerShell ou CMD)
Se você já tem o Node.js ou o Bun instalados no Windows, abra o **PowerShell** e rode:

```powershell
npm install -g opencode-ai
'''

## 2. Caso não possua o node

# Usando Winget
winget install AnomalyCo.OpenCode

# Ou usando Scoop
scoop install opencode

## 3. Caso não queira pelo terminal 

Acesse o site oficial opencode.ai ou a página de Releases no GitHub.

Baixe o executável de instalação para Windows (.exe) ou o arquivo compactado (.zip).

Execute o instalador e siga os passos na tela.

## 4. Para rodar no seu projeto, acesse a pasta do seu projeto e abra ela no terminal
 - Digite opencode, vai abrir a interface
 - Digite /models e dê enter para ver os modelos gratuitos, escolha um e comece a pedir
 - Digite /connect se quiser conectar uma chave de api do chatgpt ou do gemini por exemplo.

## 5. O quinto passo é criar, crie ou o sistema de estoque que planejamos ou o sistema de solicitações que inicamos na trilha.

