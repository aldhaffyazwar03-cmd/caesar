import argparse, sys, math
from collections import Counter

#############################################
# Caesar cipher algorithm (encrypt/decrypt) #
#############################################

def encrypt(message, key, alphabet):

    # start with empty ciphertext
    ciphertext = ""

    # iterate through each character in message
    for old_character in message:
        new_character = ""

        # if character is in alphabet -> append to ciphertext
        if(old_character in alphabet):
            index = alphabet.index(old_character)
            new_index = (index + key) % len(alphabet)
            new_character = alphabet[new_index]

        # Note: characters not defined in the alphabet are ignored

        # add new character to ciphertext
        ciphertext = ciphertext + new_character

    # return ciphertext to calling function
    return ciphertext

def decrypt(message, key, alphabet):

    # decrypting is like encrypting but with negative key
    plaintext = encrypt(message, 0 - key, alphabet)

    # return plaintext to calling function
    return plaintext


################################################
# Additional brute force analysis              #
# Tries every possible key to find the message #
################################################

def bruteForce(message, alphabet):
    for i in range(0, len(alphabet)):
        decryptedMessage = decrypt(message, i, alphabet)
        print(f"Key: {i} -> {decryptedMessage}")

def shannon_entropy(string):
    length = len(string)
    if length == 0:
        return 0
    freq = Counter(string)
    return -sum((count / length) * math.log2(count / length) for count in freq.values())

def bruteForceEntropy(message, alphabet):
    for i in range(0, len(alphabet)):
        decryptedMessage = decrypt(message, i, alphabet)
        print(f"Key: {i} ({shannon_entropy(decryptedMessage):.4f}) -> {decryptedMessage}")


#################################
# Parse command line parameters #
#################################
if __name__ == "__main__":
    # usage examples
    parser = argparse.ArgumentParser(
        description="Caesar cipher from cryptool.org",
        epilog="""Examples:

  Encrypt a message:
  %(prog)s --encrypt -m "Hello" -k 3

  Decrypt a message:
  %(prog)s --decrypt -m "Khoor" -k 3

  Bruteforce a message:
  %(prog)s --bruteforce -m "Khoor"
        """,
        # keep line breaks in the epilog
        formatter_class=argparse.RawTextHelpFormatter,
    )

    # input values (message, key, alphabet)
    input_values = parser.add_argument_group("specify inputs")
    input_values.add_argument("-m", "--message", help="message you want to encrypt or decrypt (default: %(default)s)",
                              default="TheQuickBrownFoxJumpsOverTheLazyDog", type=str, metavar="MSG")
    input_values.add_argument("-k", "--key", help="key to use to encrypt or decrypt (default: %(default)s)",
                              default=1, type=int)
    input_values.add_argument("-a", "--alphabet", help="string of allowed characters (default: %(default)s)",
                              default="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz", type=str, metavar="ALP")

    # direction (--encrypt or --decrypt)
    direction = parser.add_argument_group("choose encrypt or decrypt").add_mutually_exclusive_group()
    direction.add_argument("-e", "--encrypt", action="store_true", help="encrypt a message")
    direction.add_argument("-d", "--decrypt", action="store_true", help="decrypt a message")

    # brute force analysis
    brute_force = parser.add_argument_group("optional brute force analysis")
    brute_force.add_argument("-b", "--bruteforce", action="store_true", help="tries every possible key to find the message")
    brute_force.add_argument("-be", "--bruteforce-entropy", action="store_true", help="bruteforce the message and show the entropy")

    # show help if not parameters are set
    args = parser.parse_args(args=None if sys.argv[1:] else ["--help"])

    ####################################################
    # Execute Caesar algorithm or brute force analysis #
    # based on the given command line parameters       #
    ####################################################

    # --encrypt -> call encrypt function
    if args.encrypt:
        print(encrypt(args.message, args.key, args.alphabet))

    # --decrypt -> call decrypt function
    if args.decrypt:
        print(decrypt(args.message, args.key, args.alphabet))

    # --bruteforce -> run bruteForce analysis
    if args.bruteforce:
        bruteForce(args.message, args.alphabet)

    # --bruteforce-entropy -> display shannon entropy
    if args.bruteforce_entropy:
        bruteForceEntropy(args.message, args.alphabet)
