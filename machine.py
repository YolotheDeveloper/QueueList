queuetext = "QueueList.txt"

def adding():
  inputs = input("Enter something you wish to add: ")
  if not inputs:
    print("You added nothing. Do something for once!")
    return
  with open(queuetext, "a") as f:
    f.write(inputs + "\n")
  print("Task added to list.")

def firstTaskNoZero():
  with open(queuetext, "r") as f:
    lines = f.readlines()
  if not lines:
    print("The list is empty! Give me something to hold!")
    return
  else:
    item = lines[0].rstrip("\n")
    print(f"Needed task: {item}")

def remove_top_word():
  with open(queuetext, "r") as f:
    lines = f.readlines()
  if not lines:
    print("The list is empty! Give me something to hold!")
    return
  removed = lines[0].rstrip("\n")
  lines = lines[1:]
  with open(queuetext, "w") as f:
    f.writelines(lines)
  print(f"Removed top word: {removed}")

def main():
  while True:
    print("\nWelcome back, what is it you want me to do?\n")
    print("1. Add task\n")
    print("2. Get first task uncompleted\n")
    print("3. Remove current task\n")
    print("4. Exit\n")

    choice = input("")

    if choice == "1":
      adding()
    elif choice == "2":
      firstTaskNoZero()
    elif choice == "3":
      remove_top_word()
    elif choice == "4":
      break
    else:
      print("Invalid.")

if __name__ == "__main__":
  main()
