from flask import Flask, render_template, request

app = Flask(__name__)

def result_calculate(size, lights, device):
    """Calcula o consumo estimado com base na área, número de luminárias e aparelhos."""
    # Coeficientes usados no cálculo do consumo de energia
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5
    return size * home_coef + lights * light_coef + device * devices_coef

# 1. A primeira página (Seleção de Tamanho)
@app.route('/')
def index():
    return render_template('index.html')

# 2. A segunda página (Seleção de Luzes)
# Usando <int:size> para garantir que o valor seja numérico
@app.route('/<int:size>')
def lights(size):
    return render_template(
        'lights.html', 
        size=size
    )

# 3. A terceira página (Seleção de Eletrônicos)
@app.route('/<int:size>/<int:lights>')
def electronics(size, lights):
    return render_template(
        'electronics.html',
        size=size, 
        lights=lights                                           
    )

# 4. Cálculo Final
@app.route('/<int:size>/<int:lights>/<int:device>')
def end(size, lights, device):
    # Como definimos <int:> na rota, não precisamos mais converter aqui
    resultado = result_calculate(size, lights, device)
    return render_template(
        'end.html', 
        result=resultado
    )

# O formulário
@app.route('/form')
def form():
    return render_template('form.html')

# Resultados do formulário
@app.route('/submit', methods=['POST'])
def submit_form():
    # Declarar variáveis para a coleta dos dados
    name = request.form['name']
    email = request.form['email']
    address = request.form['address']
    date = request.form['date']

    # Salvando em um banco de dados .txt
    with open('form.txt', 'a') as f:
        f.write("Usuário " + name + '\n')
        f.write("Nome: " + name + '\n')
        f.write("Email: " + email+ '\n')
        f.write("Endereço: " + address + '\n')
        f.write("Data agendada: " + date + '\n')
        f.write("______________________________________" + '\n')

    # Aqui você pode salvar os dados ou enviá-los por email
    return render_template('form_result.html', 
                           # Coloque as variáveis aqui
                           name=name,
                           email=email,
                           address=address,
                           date=date
                           )


if __name__ == "__main__":
    app.run(debug=True)