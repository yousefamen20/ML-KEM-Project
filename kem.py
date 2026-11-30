import pykyber


# 1. Key Generation
def generate_keypair():

    alice = pykyber.ML_KEM_768()

    public_key = alice.public_key

    return alice, public_key


# 2. Encapsulation
def encapsulate(public_key):

    result = pykyber.ML_KEM_768.encapsulate(public_key)

    ciphertext = result.ciphertext
    shared_secret = result.shared_secret

    return ciphertext, shared_secret


# 3. Decapsulation
def decapsulate(alice, ciphertext):

    shared_secret = alice.decapsulate(ciphertext)

    return shared_secret
