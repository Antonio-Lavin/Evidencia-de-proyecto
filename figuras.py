
import pandas as pd
import math

def rectangulo(base, altura):
	area = base * altura
	perimetro = 2 * (base + altura)
	return area, perimetro
def circulo(radio):
	area = math.pi *radio *radio
	perimetro = radio*2 *math.pi
	return area, perimetro
def trianguloE(base):
	area = (((math.sqrt(3))/2) *base ** 2)
	perimetro = base * 3
def trianguloR(base, altura):
	area = (base * altura) / 2
	perimetro = base + altura + math.sqrt (altura ** 2 + base ** 2)

