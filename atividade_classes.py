'''# 1. Crie uma classe chamada Pessoa com o atributo nome.
Crie dois objetos (p1 e p2) e atribua nomes diferentes.
Imprima o nome de cada pessoa.

class Pessoa:
    def __init__(self, nome):
        self.nome = nome
        
p1 = Pessoa("Paulo")
p2 = Pessoa("Maria")

print(f"O nome da pessoa 1 é: {p1.nome}")
print(f"O nome da pessoa 2 é: {p2.nome}")

# 2. Crie uma classe Animal com o atributo tipo (ex: cachorro, gato).
Crie dois objetos e mostre o tipo de cada um.

class Animal:
    def __init__(self, tipo):
        self.tipo = tipo
        
a1 = Animal("cachorro")
a2 = Animal("gato")

print(f"O animal 1 é um: {a1.tipo}")
print(f"O animal 2 é um: {a2.tipo}")

# 3. Crie uma classe Carro com o atributo estado definido como 'novo'.
Crie um carro fusca e outro ferrari, mude o estado do ferrari para 'usado' e imprima os dois estados.

class Carro:
    estado = 'novo'
        
ferrari = Carro()
fusca = Carro()

ferrari.estado = 'usado'

print(f"O estado da ferrari é: {ferrari.estado}")
print(f"O estado do fusca é: {fusca.estado}")

# 4. Adicione à classe Carro um atributo cor. Crie um fusca azul e uma ferrari vermelha. Imprima o nome e a cor de cada um.

class Carro:
    def __init__(self, cor):
        self.cor = cor

fusca = Carro("azul")
ferrari = Carro("vermelha")

print(f"O fusca é: {fusca.cor}")
print(f"A ferrari é: {ferrari.cor}")

# 5. Crie uma classe Aluno com os atributos nome e nota. Peça para o usuário digitar os valores e mostre o resultado.

class Aluno:
    def __init__(self, nome, nota):
        self.nome = nome
        self.nota = nota
        
nome = input("Digite um nome: ")
nota = input("Digite uma nota: ")

print(f"{nome}, sua nota é: {nota}")

# 6. Crie uma classe ContaBancaria com o atributo saldo. Crie duas contas com saldos diferentes e mostre ambos.

class ContaBancaria:
    def __init__(self, saldo):
        self.saldo = saldo
        
conta1 = ContaBancaria("R$ 1.500")
conta2 = ContaBancaria("R$ 1.00")

print(f"Saldo conta 1: {conta1.saldo}")
print(f"Saldo conta 2: {conta2.saldo}")

# 7. Na classe ContaBancaria, adicione um método mostrar_saldo(). Chame esse método em dois objetos.

class ContaBancaria:
    def __init__(self, saldo):
        self.saldo = saldo

    def mostrar_saldo(self):
        print(f"Saldo atual: R$ {self.saldo:.2f}")

conta1 = ContaBancaria(int(1500))
conta2 = ContaBancaria(int(1.00))

conta1.mostrar_saldo()
conta2.mostrar_saldo()

# 8. Crie uma classe Produto com atributos nome e preço. Crie três produtos e exiba seus nomes e preços.

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

produto1 = Produto("arroz", 4.50)
produto2 = Produto("bolacha", 7.00)
produto3 = Produto("Sabonete", 3.50)

print(f"Produto: {produto1.nome} | Preço: R$ {produto1.preco:.2f}")
print(f"Produto: {produto2.nome} | Preço: R$ {produto2.preco:.2f}")
print(f"Produto: {produto3.nome} | Preço: R$ {produto3.preco:.2F}")

# 9. Crie uma classe Computador com o atributo ligado iniciado como False.Crie um método ligar() que muda o estado para True. Teste o método com um objeto.

class Computador:
    def __init__(self):
        self.ligado = False

    def ligar(self):
        self.ligado = True
        print("O computador foi ligado.")

pc1 = Computador()

print("Computador ligado?", pc1.ligado)

pc1.ligar()

print("Computador ligado?", pc1.ligado)

# 10. Crie uma classe Lampada com o atributo estado (acesa ou apagada).Implemente um método ligar() que altera o estado. Mostre o resultado.

class Lampada:
    def __init__(self):
        self.estado = "apagada"

    def ligar(self):
        self.estado = "acesa"
        print("A lâmpada agora está acesa.")

lampada1 = Lampada()

print("Estado inicial da lâmpada:", lampada1.estado)

lampada1.ligar()

print("Estado atual da lâmpada:", lampada1.estado)

# 11. Crie uma classe Funcionario com os atributos nome e salario. Imprima o nome e o salário de dois funcionários.

class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

funcionario1 = Funcionario("Áurea", 3000)
funcionario2 = Funcionario("Paulo", 2800)

print(f"Funcionário: {funcionario1.nome} | Salário: R$ {funcionario1.salario}")
print(f"Funcionário: {funcionario2.nome} | Salário: R$ {funcionario2.salario}")

# 12. Crie uma classe Cachorro com o método latir() que imprime "Au Au!".Crie um objeto e chame o método.

class Cachorro:
    def latir(self):
        print("Au Au!")

meu_cachorro = Cachorro()

meu_cachorro.latir()

# 13. Crie uma classe Celular com o atributo bateria. Adicione um método carregar() que aumenta o nível da bateria. Simule a recarga.

class Celular:
    def __init__(self):
        self.bateria = 0

    def carregar(self):
        while self.bateria < 100:
            self.bateria += 20 
            if self.bateria > 100:
                self.bateria = 100
            print(f"Carregando... Bateria: {self.bateria}%")
        print("Bateria totalmente carregada!")

meu_celular = Celular()

print(f"Nível inicial da bateria: {meu_celular.bateria}%")

meu_celular.carregar()

# 14. Crie uma classe Livro com os atributos titulo e autor. Crie dois livros diferentes e imprima as informações.

class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

livro1 = Livro("1984", "George Orwell")
livro2 = Livro("Dom Casmurro", "Machado de Assis")

print(f"Título: {livro1.titulo} | Autor: {livro1.autor}")
print(f"Título: {livro2.titulo} | Autor: {livro2.autor}")

# 15. Crie uma classe Aluno que receba nome e curso pelo método __init__.Crie dois alunos e exiba seus dados.

class Aluno:
    def __init__(self, nome, curso):
        self.nome = nome
        self.curso = curso

aluno1 = Aluno("Mariana", "Engenharia Civil")
aluno2 = Aluno("Pedro", "Ciência da Computação")

print(f"Nome: {aluno1.nome} | Curso: {aluno1.curso}")
print(f"Nome: {aluno2.nome} | Curso: {aluno2.curso}")

# 16. Crie uma classe Conta com saldo = 0.Crie um método depositar(valor) que soma ao saldo. Teste com dois depósitos diferentes.

class Conta:
    def __init__(self):
        self.saldo = 0
        print("Conta criada com saldo inicial de 0.")
    
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            print(f"Depósito de R${valor:.2f} realizado com sucesso.")
        else:
            print("O valor do depósito deve ser positivo.")

    def exibir_saldo(self):
        print(f"Saldo atual: R${self.saldo:.2f}")

minha_conta = Conta()
minha_conta.exibir_saldo()

minha_conta.depositar(100.50)
minha_conta.exibir_saldo()
minha_conta.depositar(250.75)
minha_conta.exibir_saldo()

# 17. Crie uma classe Conta com método sacar(valor) que diminui o saldo.Teste o saque com valores válidos e inválidos (maiores que o saldo).

class Conta:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente para sacar R$", valor)
        elif valor <= 0:
            print("Valor de saque inválido.")
        else:
            self.saldo -= valor
            print(f"Saque de R${valor} realizado com sucesso!")
            print(f"Saldo atual: R${self.saldo}")

conta1 = Conta("Paulo", 1000)

conta1.sacar(200)

conta1.sacar(900)

conta1.sacar(-50)

# 18. Crie uma classe Pessoa com método falar(). Ao chamar, o método deve imprimir "Olá, tudo bem?.
        
class Pessoa:
    def __init__(self, nome):
        self.nome = nome

    def falar(self):
        print("Olá, tudo bem?")

p1 = Pessoa("Paulo")
p1.falar()

# 19. Crie uma classe Carro que tenha marca, modelo e ano. Peça ao usuário para preencher e depois exiba as informações.

class Carro:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    def exibir_informacoes(self):
        print(f"Carro: {self.marca} {self.modelo}, Ano: {self.ano}")
        
marca = input("Digite a marca do carro: ")
modelo = input("Digite o modelo do carro: ")
ano = input("Digite o ano do carro: ")

carro1 = Carro(marca, modelo, ano)

carro1.exibir_informacoes()

# 20. Crie uma classe Retangulo que receba largura e altura. Crie um método area() que retorne o valor da área. Teste com um objeto.


class Retangulo:
    def __init__(self, largura: float, altura: float):
        self.largura = largura
        self.altura = altura

    def area(self) -> float:
        return self.largura * self.altura

r = Retangulo(3.0, 4.0)
print("Área do retângulo:", r.area())

# 21. Crie uma classe Aluno que tenha método media(n1, n2) e retorne a média. Mostre o resultado.

class Aluno:
    def __init__(self, nome):
        self.nome = nome

    def media(self, n1, n2):
        return (n1 + n2) / 2

aluno1 = Aluno("Paulo")
media_aluno = aluno1.media(7.5, 8.0)
print(f"A média do aluno {aluno1.nome} é: {media_aluno}")

# 22. Crie uma classe Produto com método desconto(percentual) que reduz o preço. Teste com um valor de 10%.

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def desconto(self, percentual):
        desconto_valor = self.preco * (percentual / 100)
        self.preco -= desconto_valor
        return self.preco

produto1 = Produto("Notebook", 3000.00)
novo_preco = produto1.desconto(10)
print(f"O novo preço do {produto1.nome} após desconto é: R$ {novo_preco:.2f}")

# 23. Crie uma classe Pessoa e adicione um atributo idade. Crie um método maior_de_idade() que retorna True se idade ≥ 18.

class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def maior_de_idade(self):
        return self.idade >= 18

p1 = Pessoa("Ana", 20)
p2 = Pessoa("João", 16)

print(f"{p1.nome} é maior de idade? {p1.maior_de_idade()}")
print(f"{p2.nome} é maior de idade? {p2.maior_de_idade()}")

# 24. Crie uma classe Banco com atributo clientes (lista). Adicione três nomes à lista e imprima todos.

class Banco:
    def __init__(self):
        self.clientes = []

    def adicionar_cliente(self, nome):
        self.clientes.append(nome)

    def listar_clientes(self):
        for cliente in self.clientes:
            print(cliente)

banco = Banco()
banco.adicionar_cliente("Paulo")
banco.adicionar_cliente("Maria")
banco.adicionar_cliente("João")     

banco.listar_clientes()

# 25. Crie uma classe Motor com atributo ligado=False. Adicione método ligar_motor() e mude o estado para True.

class Motor:
    def __init__(self):
        self.ligado = False

    def ligar_motor(self):
        self.ligado = True
        print("Motor ligado.")  
    
motor1 = Motor()    
print("Motor ligado?", motor1.ligado)
motor1.ligar_motor()
print("Motor ligado?", motor1.ligado)

# 26. Crie uma classe Casa com atributos cor e tamanho. Crie duas casas com valores diferentes e exiba os dados.

class Casa:
    def __init__(self, cor, tamanho):
        self.cor = cor
        self.tamanho = tamanho  
        
casa1 = Casa("azul", 120)
casa2 = Casa("vermelha", 200)   

print(f"Casa 1 - Cor: {casa1.cor}, Tamanho: {casa1.tamanho}m²")
print(f"Casa 2 - Cor: {casa2.cor}, Tamanho: {casa2.tamanho}m²")

# 27. Crie uma classe Pessoa com método __init__ que mostra uma mensagem “Pessoa criada”. Crie dois objetos e veja o resultado.

class Pessoa:
    def __init__(self):
        print("Pessoa criada.") 

p1 = Pessoa()
p2 = Pessoa()

# 28. Crie uma classe Carro com método mostrar_estado() que imprime o valor atual do atributo estado. Teste com dois carros.

class Carro:
    def __init__(self, estado):
        self.estado = estado

    def mostrar_estado(self):
        print(f"Estado do carro: {self.estado}")        

carro1 = Carro("novo")
carro2 = Carro("usado") 

carro1.mostrar_estado()
carro2.mostrar_estado()

# 29. Crie uma classe Computador com método info() que mostra “Computador ligado” se o atributo ligado=True. Teste com dois objetos.

class Computador:
    def __init__(self, ligado):
        self.ligado = ligado

    def info(self):
        if self.ligado:
            print("Computador ligado")
        else:
            print("Computador desligado")   
            
comp1 = Computador(True)
comp2 = Computador(False)   

comp1.info()
comp2.info()

# 20. Crie uma classe Aluno e um método situacao(nota) que imprime “Aprovado” se nota ≥ 7 e “Reprovado” caso contrário. Teste com duas notas diferentes.

class Aluno:
    def __init__(self, nome):
        self.nome = nome

    def situacao(self, nota):
        if nota >= 7:
            print("Aprovado")
        else:
            print("Reprovado")  
            
aluno1 = Aluno("Paulo")
aluno1.situacao(8)
aluno1.situacao(5)'''






        








