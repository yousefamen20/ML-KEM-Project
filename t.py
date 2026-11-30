import pykyber

# Generate Key Pair
alice = pykyber.ML_KEM_768()

# Extract Public Key
public_key = alice.public_key

# Encapsulation (Bob)
result = pykyber.ML_KEM_768.encapsulate(public_key)

ciphertext = result.ciphertext
bob_secret = result.shared_secret


# Decapsulation (Alice)
alice_secret = alice.decapsulate(ciphertext)

if bob_secret == alice_secret:
    print("Shared Secrets Match: TRUE")
else:
    print("Shared Secrets Match: FALSE")