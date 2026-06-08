import numpy
import plotly.express

vetor_a = numpy.linspace(10,1000,100)
vetor_b = numpy.linspace(10,3000,100)
vetor_c = numpy.linspace(10,8000,100)

print(f'{vetor_a}\n')
print(f'{vetor_b}\n')
print(f'{vetor_c}\n')

numpy.savetxt('vetor_a.txt', vetor_a, fmt='%f', delimiter=';')
numpy.savetxt('vetor_b.txt', vetor_b, fmt='%f', delimiter=';')
numpy.savetxt('vetor_c.txt', vetor_c, fmt='%f', delimiter=';')

