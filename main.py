from recognition import send_recognition, display_recognition


def main():
    print("SGER - Micro-Reconhecimento")
    print("---------------------------")

    sender = input("Nome do remetente: ")
    recipient = input("Nome do destinatario: ")
    badge = input("Reconhecimento: ")

    recognition = send_recognition(sender, recipient, badge)

    print("\nReconhecimento enviado com sucesso!")
    display_recognition(recognition)


if __name__ == "__main__":
    main()
