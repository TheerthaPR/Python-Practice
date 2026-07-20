commands = {
    "ls": "Lists files and directories",
    "pwd": "Shows the current directory",
    "cd": "Changes the current directory",
    "mkdir": "Creates a new directory",
    "touch": "Creates a new file",
    "rm": "Deletes files",
    "cp": "Copies files",
    "mv": "Moves or renames files",
    "cat": "Displays file contents",
    "grep": "Searches text in files",
    "chmod": "Changes file permissions",
    "sudo": "Runs commands as administrator"
}

print("Linux Command Helper\n")

command = input("Enter a Linux command: ")

if command in commands:
    print("\nMeaning:")
    print(commands[command])
else:
    print("Command not found.")