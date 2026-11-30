
from decryption import decrypt_file
from regression import train_and_test


def main():

    print("5KM RUNNING TIME PREDICTION")

    try:
        private_data = decrypt_file()

        try:
            train_and_test(private_data)

        finally:
            private_data.close()

        print("\nPROCESS COMPLETED")
        print("Public dataset: Used for training.")
        print("Private dataset: Decrypted in memory for testing.")
        print("Private dataset: Stored in encrypted format.")

    except Exception as error:
        print("\nERROR:", error)


if __name__ == "__main__":
    main()
