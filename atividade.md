Atividade Prática: Criando uma API de Produtos com FastAPI

Objetivo da Atividade

O objetivo desta atividade é praticar os conceitos fundamentais do desenvolvimento de APIs REST utilizando o framework FastAPI. Você irá construir um CRUD completo (Create, Read, Update, Delete) para gerenciar um catálogo de produtos, utilizando uma estrutura de dados em memória (uma lista Python) para simular um banco de dados.

Regra de Ouro: O foco aqui é o aprendizado prático. Leia atentamente os requisitos, consulte a documentação oficial do FastAPI e do Pydantic quando tiver dúvidas, e escreva o seu próprio código!

Pré-requisitos e Configuração Inicial

Antes de começar a codificar as rotas, garanta que o seu ambiente está preparado:

Crie uma pasta chamada teste no mesmo nivel da pasta backend.

Crie um arquivo principal chamado main.py e instancie a aplicação FastAPI.

Parte 1: Modelagem dos Dados e "Banco de Dados"

Para que nossa API receba e envie dados organizados e validados, precisamos definir a estrutura de um Produto e onde eles ficarão armazenados.

1.1. O Modelo de Dados (Schema)

Utilize a biblioteca Pydantic (BaseModel) para criar uma classe que represente um Produto. Pense nos atributos essenciais que um produto de e-commerce deve ter:

Identificador único (id): Um número inteiro. (Dica: Avalie se o id deve ser obrigatório na hora de criar um produto ou se pode ser opcional/gerado automaticamente).

Nome (nome): Um texto (string).

Descrição (descricao): Um texto opcional (pode ser None caso o usuário não informe).

Preço (preco): Um número decimal (float).

Em estoque (disponivel): Um valor booleano (True ou False), que pode ter um valor padrão como True.

1.2. A Lista de Produtos

No escopo global do seu arquivo main.py, crie uma lista Python vazia (ou já pré-populada com 2 ou 3 dicionários/objetos de exemplo) para armazenar os produtos enquanto a aplicação estiver rodando.

Parte 2: Implementando as Operações (Endpoints)

Você deverá implementar quatro funções (rotas) principais. Atente-se aos métodos HTTP corretos, aos caminhos (URLs) e aos códigos de status HTTP adequados para cada situação.

1. Criar Produto (POST)

Rota sugerida: /produtos

O que deve fazer: Receber os dados de um novo produto no corpo da requisição (Request Body) validados pelo seu modelo Pydantic.

Regras de negócio:

Garanta que o produto tenha um id único antes de salvá-lo (você pode pedir o id no envio ou gerar um automaticamente com base no tamanho da lista/último ID).

Adicione o novo produto à sua lista em memória.

Retorno: Deve retornar o produto recém-criado e o status HTTP 201 (Created).

2. Listar Produtos (GET)

Rota sugerida: /produtos

O que deve fazer: Retornar todos os produtos cadastrados na sua lista.

Desafio Extra (Opcional): Que tal adicionar um Query Parameter opcional chamado apenas_disponiveis (booleano)? Se for True, a função deve filtrar e retornar apenas os produtos que estão em estoque!

Retorno: A lista de produtos (mesmo que esteja vazia) com status HTTP 200 (OK).

3. Atualizar Produto (PUT)

Rota sugerida: /produtos/{produto_id}

O que deve fazer: Receber o produto_id pela URL (Path Parameter) e os novos dados do produto pelo corpo da requisição (Request Body).

Regras de negócio:

Percorra a lista de produtos procurando pelo item que possui o id informado na URL.

Se encontrar, atualize os dados desse produto com as novas informações recebidas.

Se não encontrar nenhum produto com esse id, você deve interromper a execução e lançar uma exceção HTTP (HTTPException) com o status 404 (Not Found) e uma mensagem explicativa (ex: "Produto não encontrado").

Retorno: O produto atualizado e status HTTP 200 (OK).

4. Deletar Produto (DELETE)

Rota sugerida: /produtos/{produto_id}

O que deve fazer: Receber o produto_id pela URL (Path Parameter) e remover o item correspondente da lista.

Regras de negócio:

Busque o produto na lista pelo id.

Se encontrar, remova-o da lista.

Se não encontrar, lance uma HTTPException com o status 404 (Not Found).

Retorno: Uma mensagem confirmando a exclusão (ex: {"mensagem": "Produto removido com sucesso"}) com status HTTP 200 (OK) ou retorne vazio com status 204 (No Content).

Parte 3: Testando sua API

O FastAPI gera automaticamente uma documentação interativa para você testar suas rotas sem precisar instalar ferramentas externas.

Inicie o servidor no terminal (ex: fastapi dev main.py ou uvicorn main:app --reload).

Abra o navegador e acesse: http://127.0.0.1:8000/docs (Swagger UI).

Siga este roteiro de testes na interface:

Teste 1: Liste os produtos (deve vir vazio ou com os itens iniciais).

Teste 2: Crie 3 produtos diferentes usando a rota POST.

Teste 3: Liste os produtos novamente para confirmar que foram salvos.

Teste 4: Atualize o preço de um dos produtos usando a rota PUT.

Teste 5: Tente atualizar ou deletar um ID que não existe (ex: ID 999) e verifique se a API retorna o erro 404 corretamente.

Teste 6: Delete um produto existente e liste novamente para confirmar que ele sumiu.

Dicas de Ouro e Conceitos para Pesquisar

Se travar em algum ponto, pesquise pelos seguintes termos na documentação oficial do FastAPI (fastapi.tiangolo.com):

Request Body (Corpo da Requisição)

Path Parameters (Parâmetros de Rota)

Query Parameters (Parâmetros de Consulta)

Handling Errors / HTTPException (Tratamento de Erros)

Response Status Code (Códigos de Status HTTP)

Critérios de Avaliação

[ ] A aplicação inicia sem erros de sintaxe ou importação.

[ ] O modelo Pydantic valida os tipos de dados corretamente (ex: rejeita texto no campo de preço).

[ ] As 4 operações (Criar, Listar, Atualizar, Deletar) funcionam conforme o esperado.

[ ] A API trata corretamente tentativas de alterar ou excluir IDs inexistentes (retornando erro 404).

[ ] O código está limpo, legível e com nomes de variáveis/funções descritivos.