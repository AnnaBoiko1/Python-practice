#Decimal to binary converter program.
input=int(input('Please put decimal number: '))
def dec_to_bin(num):
    bin_num = bin(num)
    output = str(bin_num).lstrip('0b')
    return output
print(dec_to_bin(input))