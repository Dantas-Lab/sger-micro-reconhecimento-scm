def send_recognition(sender, recipient, badge):
    return {
        "sender": sender,
        "recipient": recipient,
        "badge": badge
    }


def display_recognition(recognition):
    print(f"Sender: {recognition['sender']}")
    print(f"Recipient: {recognition['recipient']}")
    print(f"Badge: {recognition['badge']}")
