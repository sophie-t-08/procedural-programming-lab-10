import hashlib
message = "meet me at 5 pm at the park"
hash_object = hashlib.sha256(message.encode())
hash_hex = hash_object.hexdigest()
print("SHA-256 hash:", hash_hex)

def verify_letter(message, given_hash):
    hash_object = hashlib.sha256(message.encode())
    calculated_hash = hash_object.hexdigest()
    return calculated_hash == given_hash

print(verify_letter(message, hash_hex))