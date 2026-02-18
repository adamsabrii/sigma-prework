# Assume input looks like '[1, 5, 11, -100]'
inputs = input("Input a list of integers: ").replace(
    '[', '').replace(']', '').replace(' ', '')
inputs_list = inputs.split(',')
integers = [int(item) for item in inputs_list]
print([sorted(integers)[0], sorted(integers)[-1]])
