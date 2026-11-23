import math


def calculadora(*args, type_of_thing="sum"):
  if not args:
    return None

  op = type_of_thing.strip().lower()

  if op == "sum":
    return sum(args)
  elif op == "average":
    return sum(args) / len(args)
  elif op == "max":
    return max(args)
  elif op == "min":
    return min(args)
  elif op == "product":
    return math.prod(args)
  else:
    raise ValueError(f"We ran into an error: '{type_of_thing}'")


def main():
  works = {"sum", "average", "max", "min", "product"}

  print("do one of these: Sum, Average, Max, Min, Product")
  type_of_thing = (
      input("do something or we just add?: ")
      .strip()
      .lower()
  )

  if not type_of_thing:
    type_of_thing = "sum"
  elif type_of_thing not in works:
    print(f"This does not work '{type_of_thing}'. Please choose from: {', '.join(works)}.")
    return

  numbers = []
  print("\nEnter numbers one by one. Type 'done' when you are finished:")

  while True:
    user_input = input("Enter a number (or 'done'): ").strip().lower()

    if user_input == "done":
      break

    try:
      num = float(user_input)
      numbers.append(num)
    except ValueError:
      print("We ran into an error")

  if not numbers:
    print("gng you entered nothing lol")
    return

  result = calculadora(*numbers, type_of_thing=type_of_thing)

  if result.is_integer():
    result = int(result)

  print(f"\nThe {type_of_thing} of {numbers} is: {result}")

main()
