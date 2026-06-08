import numpy
import time

#1 - numpy
#ex1
ndarray1 = numpy.zeros(100000)
print(f' 1 - Conteúdo da Lista: {ndarray1}, o tamanho: {len(ndarray1)}')
#ex2
ndarray1 = numpy.ones(100000)
print(f' 2 - Conteúdo da Lista: {ndarray1}, o tamanho: {len(ndarray1)}')
#ex3
ndarray1 = numpy.linspace(10, 1000, 1000)
print(f' 3 - Conteúdo da Lista: {ndarray1}, o tamanho: {len(ndarray1)}')

#2 - time
# python
start_time = time.time()
lista = [0] * 1000000000
end_time = time.time()
elapsed_time = end_time - start_time
print(f'A criação de uma lista de 1 bilhão de elementos levou {elapsed_time}')

#numpy
start_time = time.time()
ndarray = numpy.zeros(1000000000)
end_time = time.time()
elapsed_time = end_time - start_time
print(f'A criação de um ndarray de 1 bilhão de elementos levou {elapsed_time}')


#3 - time reduzido
start_time = time.time()
ndarray_uint8 = numpy.zeros(1000000000, dtype='uint8')
end_time = time.time()
elapsed_time = end_time - start_time
print(f'A criação de um ndarray com 1 bilhão de elementos em int de 8 não sinalizado levou {elapsed_time}')

#4 - Vetor, Matriz e Tensor
rng = numpy.random.default_rng()
vetor = rng.random(4)
print(f'Array de 1 Dimensão (VETOR) randômico:\n{vetor}\n')

matriz = rng.random([4,4])
m_coluna = numpy.sort(matriz, axis=0)
print(f'Array de 2 Dimensões (MATRIZ) randômico:\n{m_coluna}\n')

tensor = rng.random([4,4,4])
print(f'Array de 3 Dimensões (TENSOR) randômico:\n{tensor}\n')
