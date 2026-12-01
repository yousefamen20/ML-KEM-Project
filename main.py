from kem import generate_keypair, encapsulate, decapsulate


print("=" * 45)
print("          ML-KEM-768 PROJECT")
print("=" * 45)


# STEP 1: KEY GENERATION
alice, public_key = generate_keypair()

print("\n[1] KEY GENERATION")
print("Public Key Size:", len(public_key), "bytes")


# STEP 2: ENCAPSULATION
ciphertext, bob_secret = encapsulate(public_key)

print("\n[2] ENCAPSULATION")
print("Ciphertext Size:", len(ciphertext), "bytes")
print("Bob Shared Secret Size:", len(bob_secret), "bytes")


# STEP 3: DECAPSULATION
alice_secret = decapsulate(alice, ciphertext)

print("\n[3] DECAPSULATION")
print("Alice Shared Secret Size:", len(alice_secret), "bytes")


# STEP 4: VERIFY SHARED SECRETS
print("\n[4] VERIFICATION")
print("Bob Secret:  ", bob_secret.hex())
print("Alice Secret:", alice_secret.hex())

if bob_secret == alice_secret:
    print("Shared Secrets Match: TRUE")
else:
    print("Shared Secrets Match: FALSE")


assert bob_secret == alice_secret

print("\nML-KEM COMPLETED SUCCESSFULLY!")