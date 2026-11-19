import random
import scanner

#function 1: scanner.isValidUserName()
#tests were normal, invalid, empty, and long inputs

print("\n=== Function 1: isValidUserName() ===")
print("\nManual tests:")
testInputs = ["student", "admin", "", 1234567, None, ["admin"], "A" * 10000, "us\nername", "domain", "user_email"]

for testInput in testInputs:
    result = scanner.isValidUserName(testInput)
    print(f"Input: {repr(testInput)[:80]} | Result: {result}")

#f1's randomized fuzz testing
#generates 100 random usernames and then checks for exceptions

print("\nRandomized tests for function 1:")
for i in range(100):
    length = random.randint(0, 100)
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&* "
    testInput = "".join(random.choices(characters, k=length))
    try:
        result = scanner.isValidUserName(testInput)
        print(f"Test {i + 1}: Input: {repr(testInput)[:80]} | Result: {result}")
    except Exception as error:
        print(f"Test {i + 1}: ERROR with input {repr(testInput)[:80]}")
        print(f"Exception: {error}")



#function 2: scanner.isValidPasswordName()
#tests normal, invalid, empty, and long inputs

print("\n=== Function 2: isValidPasswordName() ===")
print("\nManual tests:")
passwordInputs = ["password", "adminPassword", "", 1234567, None, ["password"], "P" * 10000, "pass\nword", "password_hash", "secret_file"]

for testInput in passwordInputs:
    try:
        result = scanner.isValidPasswordName(testInput)
        print(f"Input: {repr(testInput)[:80]} | Result: {result}")
    except Exception as error:
        print(f"ERROR with input {repr(testInput)[:80]}: {error}")

#f2's randomized fuzz testing
#generates 100 random password names and then checks for exceptions

print("\nRandomized tests for function 2:")
for i in range(100):
    length = random.randint(0, 100)
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&* "
    testInput = "".join(random.choices(characters, k=length))
    try:
        result = scanner.isValidPasswordName(testInput)
        print(f"Test {i + 1}: Input: {repr(testInput)[:80]} | Result: {result}")
    except Exception as error:
        print(f"Test {i + 1}: ERROR with input {repr(testInput)[:80]}")
        print(f"Exception: {error}")



#function 3: scanner.isValidKey()
#tests normal, invalid, empty, and long inputs

print("\n=== Function 3: isValidKey() ===")
print("\nManual tests:")

keyInputs = ["secret_key", "tls.crt", "username", "", 1234567, None, ["key"], "K" * 10000, "private_key", "SECRET_KEY"]

for testInput in keyInputs:
    try:
        result = scanner.isValidKey(testInput)
        print(f"Input: {repr(testInput)[:80]} | Result: {result}")
    except Exception as error:
        print(f"ERROR with input {repr(testInput)[:80]}: {error}")

#3 randomized fuzz testing
#generates 100 random key names and checks for exceptions

print("\nRandomized tests for function 3:")

for i in range(100):
    length = random.randint(0, 100)
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&* "
    testInput = "".join(random.choices(characters, k=length))

    try:
        result = scanner.isValidKey(testInput)
        print(f"Test {i + 1}: Input: {repr(testInput)[:80]} | Result: {result}")
    except Exception as error:
        print(f"Test {i + 1}: ERROR with input {repr(testInput)[:80]}")
        print(f"Exception: {error}")
