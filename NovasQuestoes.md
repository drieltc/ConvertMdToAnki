# Principais características que fazem os BDs se sobressaírem em relação às abordagens de processamento de arquivos (Navathe)
- Natureza Autodescritiva - armazenamento de metadados
- Isolamento entre programas e dados - abstração de dados
- Suporte a multiplas visões de dados - cada visão atende necessidades específicas de grupos específicos
- Compartilhamento de dados e processamento de transação multiusuário - vários usuários acessam e manipulam os mesmos dados simultaneamente

# Definição de Banco de Dados
Conjunto organizado de informações relacionadas

# Propriedades implícitas dos BDs (Navathe)
- Minimundo - o BD representa algum aspecto do mundo real
- Logicamente coerente - os dados pertencem a um contexto
- Finalidade específicas

# BD x SGBD
- Conjunto organizado de informações relacionadas
- Software que permite a definição, criação, manipulação e gerenciamento de um BD

# O que fica armazenado no dicionário de dados?
Metadados (nomes das tabelas e dos atributos, tipos dos atributos, chaves, restrições...)

# Propriedades desejáveis em BDs
- Confiabilidade
- Disponibilidade
- Integridade
- Segurança
- Desempenho
- Escalabilidade
- Flexibilidade

# Defina a proriedade da Confiabilidade
- Dados armazenados devem ser
- Precisos
- Consistentes
- Protegidos contra falhas de hardware
- Protegidos contra falhas de software
- Protegidos contra acesso não autorizado

# Defina a propriedade da Disponibilidade
O BD deve estar sempre funcionando e acessível para usuários autorizados

# Defina a propriedade da Integridade
- Dados devem estar protegidos contra alterações não autorizadas ou indevidas
- Restrições de Integridade devem ser aplicadas

# Defina a propriedade da Segurança
- Acesso ao BD deve ser controlado e limitado a usuários autorizados
- Dados devem ser protegidos contra ameaças internas e externas

# Defina a propriedade do Desempenho
- O BD deve ser capaz de processar grandes volumes de dados rapidamente
- Otimizações de desempenho devem ser feitas

# Defina a propriedade da Escalabilidade
- O BD deve seer capaz de lidar com um aumento na quantidade de dados armazenados ou no número de usuários

# Defina a propriedade da Flexibilidade
- o BD deve perimitir que os dados sejam modelados de acordo com as necessidades do negócio em constante evolução

# Quais são os níveis de abstração dos BDs?
- Modelo Físico
- Modelo Lógico
- Modelo Conceitual

# Características do Modelo Conceitual
- Visão mais abstrata
- Foca nos dados e seus relacionamentos
- Independe de SGBD
- Usa diagramas (como o ER)

# Características do Modelo Lógico
- Traduz o modelo conceitual para estruturas relacionais (tabelas e colunas)
- Foca nas estruturas e regras de negócio
- Independe de SGBD
- Define tipos de dados, chaves e restrições

# Características do Modelo Físico
- Especifica como os dados são armazenados fisicamente no SGBD escolhido
- Depende do SGBD
- Define detalhes (tipos específicos, índices, partições, tabelas, triggers...)

# Instância de BD
- Execução ativa de um SGBD
- Conjunto de processos em execução
- Conjunto de estruturas de memória que operam sobre os dados

# Principais Funções do SGBD
- Definição do Esquema
- Controle de redundância, acesso, e concorrência
- Integridade, backup e recuperação dos Dados
- Gerenciamento de transações
- Fornecimento de linguagem para consulta

# Quais são as propriedades ACID?
- Atomicidade
- Consistência
- Isolamento
- Durabilidade

# Defina a Propriedade da Atomicidade
Cada transação é uma unidade **indivisível** de trabalho

# Defina a Propriedade da Consistência
Toda transações levarão o BD de um estado consistente para outro estado consistente, respeitando todas as regras

# Defina a Propriedade do Isolamento
Nenhuma transação interfere em outra, mesmo que ocorram simultaneamente

# Defina a Propriedade da Durabilidade
Uma vez confirmada a transação, o BD **jamais** retornará para um estado em que essa transação não existia

# Características dos SGBDs Hierárquicos
- Informações só podiam ser obtidas a partir de um nó raiz
- Rígido
- Pouco escalável

# Características dos SGBDs em Rede
- Um registro podia tervários pais e filhos
- Difícil compreensão
- Pouco flexível

# Características dos SGBDs Relacionais
- Permite que os dados sejam organizados em tabelas
- Simples
- Flexível

# Características dos SGBDs Orientados a Objetos
Podem armazenar objetos complexos nativamente

# Características dos SGBDs Objeto-Relacionais
Combinam SGBDs Relacionais e SGBDs Orientados a Objetos

# Características dos SGBDs NoSQL
- Lida com grandes volumes de dados não estruturados (ou semiestruturados)
- Arquitetura distribuída
- Flexibilidade na modelagem dos dados
