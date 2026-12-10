data = {
    'Mia': {'scores': [84, 91]},
    'Leo': {'scores': [70, 80]},
}
print(data['Mia']['scores'][1])
data['Leo']['scores'].append(95)
print('Leo:', data['Leo']['scores'])
