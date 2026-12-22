



# Abbyy Vantage
  
Send files to ABBYY Vantage and run skills to analyze them.  

*Read this in other languages: [English](Manual_Abbyy_Vantage.md), [Português](Manual_Abbyy_Vantage.pr.md), [Español](Manual_Abbyy_Vantage.es.md)*
  
![banner](imgs/Banner_Abbyy_Vantage.png o jpg)
## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  

## How to use this module

Before using the module, make sure you have access to an ABBYY Vantage account and the skills you want to run. In Rocketbot Studio, connect to ABBYY Vantage first, then use **Upload image to analyze** and select the skill and file to process.

See the [module manual](https://github.com/rocketbot-cl/Abbyy_Vantage/blob/master/example/Manual_Abbyy_Vantage.pdf) for additional details.


## Description of the commands

### Connects to Abbyy Vantage
  
Connects to Abbyy Vantage
|Parameters|Description|example|
| --- | --- | --- |
|Username||username|
|Password||********|
|Assign result to variable||Variable|
|Optional timeout (seconds)|Optional timeout for each request. Leave blank to use the default values.|seconds|

### Upload image to analyze
  
Upload an image to analyze
|Parameters|Description|example|
| --- | --- | --- |
|Select the skill to use|||
|Select a file||C:/User/Documents|
|Assign result to variable||Variable|
|Optional timeout (seconds)|Optional timeout for each request. Leave blank to use the default values.|seconds|
