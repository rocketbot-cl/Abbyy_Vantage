



# ABBYY Vantage
  
Envia arquivos ao ABBYY Vantage e executa skills para analisá-los.  

*Read this in other languages: [English](Manual_Abbyy_Vantage.md), [Português](Manual_Abbyy_Vantage.pr.md), [Español](Manual_Abbyy_Vantage.es.md)*
  
![banner](imgs/Banner_Abbyy_Vantage.png o jpg)
## Como instalar este módulo
  
Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.  



## Como usar este modulo

Antes de usar o modulo, tenha acesso a uma conta ABBYY Vantage e as skills que deseja executar. No Rocketbot Studio, conecte-se primeiro ao ABBYY Vantage e depois use **Upload image to analyze** para selecionar a skill e o arquivo que deseja processar.

Consulte o [manual do modulo](https://github.com/rocketbot-cl/Abbyy_Vantage/blob/master/example/Manual_Abbyy_Vantage.pdf) para mais detalhes.

## Descrição do comando

### Conecta-se ao ABBYY Vantage
  
Conecta-se ao ABBYY Vantage
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Nome de usuário||Nome de usuário|
|Senha||********|
|Atribuir resultado à variável||Variável|
|Timeout opcional (segundos)|Tempo limite opcional para cada solicitacao em segundos. Vazio usa os valores padrao.|segundos|

### Enviar imagem para análise
  
Enviar uma imagem para análise
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Selecione a skill a ser usada|||
|Selecione um arquivo||C:/User/Documents|
|Atribuir resultado à variável||Variável|
|Timeout opcional (segundos)|Tempo limite opcional para cada solicitacao em segundos. Vazio usa os valores padrao.|segundos|
