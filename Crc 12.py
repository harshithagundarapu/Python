 def XOR():
 global check_value, gen_poly
 for j in range(1, len(gen_poly)):
 if check_value[j] == gen_poly[j]:
 check_value[j] = '0'
 else:
 check_value[j] = '1'
 def crc():
 global data, check_value, gen_poly, data_length
 check_value = list(data[:len(gen_poly)])
 i = len(gen_poly)
 while i <= data_length + len(gen_poly) - 1:
 if check_value[0] == '1':
 XOR()
 for j in range(len(gen_poly) - 1):
 check_value[j] = check_value[j + 1]
 if i < len(data):
 check_value[len(gen_poly) - 1] = data[i]
 else:
 check_value[len(gen_poly) - 1] = '0'
 i += 1
 def receiver():
 global data, check_value
 data = input("\nEnter the received data: ")
 print("\n-----------------------------")
 print("Data received:", data)
 crc()
 remainder = "".join(check_value[:len(gen_poly)-1])
 if '1' in remainder:
   print("\nError detected")
 else:
   print("\nNo error detected")
 data = input("Enter data to be transmitted: ")
 gen_poly = input("Enter the Generating Polynomial: ")
 data_length = len(data)
 data = data + '0' * (len(gen_poly) - 1)
 print("\n----------------------------------------")
 print("Data padded with n-1 zeros :", data)
 print("----------------------------------------")
 check_value = []
 crc()
 crc_bits = "".join(check_value[:len(gen_poly)-1])
 print("\nCRC or Check Value is :", crc_bits)
 final_data = data[:data_length] + crc_bits
 print("----------------------------------------")
 print("Final data to be sent :", final_data)
 print("----------------------------------------")
 receiver()
