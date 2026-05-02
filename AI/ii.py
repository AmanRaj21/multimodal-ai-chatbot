from json import dump

with open(r"Data\ChatLog.json", "w") as f:
    dump([], f, indent=4)

print("Chat log has been cleared.")
