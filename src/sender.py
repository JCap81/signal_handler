# Rule 01: is the sender a supplier contact?
# Uses a file to mock an email.
# Next iteration should add input at line level.

import json
from email.utils import parseaddr

dataFolder = "data"
emailFolder = "evals"

# utility function
def openFile(fileName, location):
    try:
        with open(location+"/"+fileName,"r",encoding="utf-8") as f:
            data = json.load(f)
            print("succest opening: "+fileName)
            return data
    except ValueError as e:
        print("Error: ", e)

# 1. identify the send from the email.
# take a JSON file as input for the email.
def get_sender(message):
    if (message==""):
        print("No email received")
        return

    try:
        s = parseaddr(message["from"].lower())
        return s[1]
    except ValueError as e:
        print("Error: ", e)
        return
   
# 2. check if the sender matches any contact
def find_contact (contacts, sender):
    if sender=="":
        print("Sender's email is empty.")
        return
    else:
        print("Look up for: " + sender)

    try:    
        match = None
        for contact in contacts:
            if contact["email"] == sender:
                match=contact
                break
            else:
                match="No contact"
        return match
    except ValueError as e:
        print("Error: ", e)
        return

if __name__ == "__main__":
    contacts = openFile("supplier_contacts.json",dataFolder)
    message = openFile("email.json",emailFolder)
    sender = get_sender(message)
    print(sender, "->", find_contact(contacts, sender))