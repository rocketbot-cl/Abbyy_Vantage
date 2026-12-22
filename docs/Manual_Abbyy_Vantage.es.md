



# Abbyy Vantage
  
Envia archivos a ABBYY Vantage y ejecuta skills para analizarlos.  

*Read this in other languages: [English](Manual_Abbyy_Vantage.md), [Português](Manual_Abbyy_Vantage.pr.md), [Español](Manual_Abbyy_Vantage.es.md)*
  
![banner](imgs/Banner_Abbyy_Vantage.png o jpg)
## Como instalar este módulo
  
Para instalar el módulo en Rocketbot Studio, se puede hacer de dos formas:
1. Manual: __Descargar__ el archivo .zip y descomprimirlo en la carpeta modules. El nombre de la carpeta debe ser el mismo al del módulo y dentro debe tener los siguientes archivos y carpetas: \__init__.py, package.json, docs, example y libs. Si tiene abierta la aplicación, refresca el navegador para poder utilizar el nuevo modulo.
2. Automática: Al ingresar a Rocketbot Studio sobre el margen derecho encontrara la sección de **Addons**, seleccionar **Install Mods**, buscar el modulo deseado y presionar install.  



## Como usar este modulo

Antes de usar el modulo, asegurese de tener acceso a una cuenta de ABBYY Vantage y a las skills que desea ejecutar. En Rocketbot Studio, conectese primero a ABBYY Vantage y luego use **Upload image to analyze** para seleccionar la skill y el archivo que desea procesar.

Consulte el [manual del modulo](https://github.com/rocketbot-cl/Abbyy_Vantage/blob/master/example/Manual_Abbyy_Vantage.pdf) para obtener mas detalles.


## Descripción de los comandos

### Conectar a Abbyy Vantage
  
Conectar a Abbyy Vantage
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Nombre de usuario||usuario|
|Password||********|
|Asignar resultado a variable||Variable|
|Timeout opcional (segundos)|Timeout opcional para cada solicitud en segundos. Vacio usa los valores predeterminados.|segundos|

### Subir imagen para analizar
  
Subir una imagen para analizar
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Seleccione el skill a usar|||
|Seleccionar un archivo||C:/Usuario/Documentos|
|Asignar resultado a variable||Variable|
|Timeout opcional (segundos)|Timeout opcional para cada solicitud en segundos. Vacio usa los valores predeterminados.|segundos|
