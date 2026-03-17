import sys

count = 0
block = 0
shift_amount = int(sys.argv[1])

message = ""
for word in sys.stdin:
  message += word

message = message.upper()

clean_message = ""
for character in message:
  if 'A' <= character <= 'Z':
    clean_message += character

final = ""
for letter in clean_message:
  new_letter = chr((ord(letter) - ord('A') + shift_amount) % 26 + ord('A'))
  final += new_letter

for character in final:
  print(character, end="")
  count += 1

  if count % 5 == 0:
    print(" ", end="")
    block += 1

  if block == 10:
    print()
    block = 0

print()

