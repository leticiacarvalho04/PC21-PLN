# executar o pip install googletrans==4.0.0-rc1 para rodar o código abaixo
from googletrans import Translator

translator = Translator()

frase = input("Digite uma frase em inglês ou português: ")

detected = translator.detect(frase).lang

if detected == "en":
    traducao = translator.translate(frase, src="en", dest="pt")
    print("Tradução para português:", traducao.text)
else:
    traducao = translator.translate(frase, src="pt", dest="en")
    print("Tradução para inglês:", traducao.text)

# exemplo problemático
exemplo = "When did the old guy kick the bucket?"

traducao_exemplo = translator.translate(exemplo, src="en", dest="pt")

print("Frase original:", exemplo)
print("Tradução obtida:", traducao_exemplo.text)
print("Problema: 'To kick the bucket' ao pé da letra “chutar o balde”, é uma gíria em inglês, significando “morrer”.")
print("A tradução literal ('Quando o velho chutou o balde?') não transmite o verdadeiro sentido.")