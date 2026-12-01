import random
import scanner

random.seed(42)
unexpectedFailures = 0
expectedExceptions = 0

#function 1: scanner.isValidUserName()
#tests were normal, invalid, empty, and long inputs

print("\n=== Function 1: isValidUserName() ===")
print("\nManual tests:")
testInputs = ["student", "admin", "", 1234567, None, ["admin"], "A" * 10000, "us\nername", "domain", "user_email"]
expectedResults = [True, True, True, False, False, False, True, True, False, False]


for i in range(len(testInputs)):
    testInput = testInputs[i]
    expected = expectedResults[i]
    try:
        result = scanner.isValidUserName(testInput)
        print(f"Input: {repr(testInput)[:80]} | Result: {result}")
        if result != expected:
            print(f"MISMATCH: Expected {expected}")
            unexpectedFailures += 1
    except Exception as error:
        print(f"ERROR with input {repr(testInput)[:80]}: {error}")
        unexpectedFailures += 1

#f1's randomized fuzz testing
#generates 100 random usernames and then checks for exceptions


for i in range(100):
    length = random.randint(0, 100)
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&* "
    testInput = "".join(random.choices(characters, k=length))
    testInput = random.choice([testInput, testInput + "_email", testInput + "domain", None, 12345, [testInput]])
    try:
        result = scanner.isValidUserName(testInput)
        print(f"Test {i + 1}: Input: {repr(testInput)[:80]} | Result: {result}")
        if not isinstance(result, bool):
            print("MISMATCH: Expected a boolean")
            unexpectedFailures += 1
        elif isinstance(testInput, str) and ("_email" in testInput or "domain" in testInput) and result != False:
            print("MISMATCH: Forbidden pattern was accepted")
            unexpectedFailures += 1
    except Exception as error:
        print(f"Test {i + 1}: ERROR with input {repr(testInput)[:80]}")
        print(f"Exception: {error}")
        unexpectedFailures += 1



#function 2: scanner.isValidPasswordName()
#tests normal, invalid, empty, and long inputs

print("\n=== Function 2: isValidPasswordName() ===")
print("\nManual tests:")
passwordInputs = ["password", "adminPassword", "", 1234567, None, ["password"], "P" * 10000, "pass\nword", "password_hash", "secret_file"]
expectedResults = [True, True, True, False, False, False, True, True, False, False]


for i in range(len(passwordInputs)):
    testInput = passwordInputs[i]
    expected = expectedResults[i]
    try:
        result = scanner.isValidPasswordName(testInput)
        print(f"Input: {repr(testInput)[:80]} | Result: {result}")
        if result != expected:
            print(f"MISMATCH: Expected {expected}")
            unexpectedFailures += 1
    except Exception as error:
        print(f"ERROR with input {repr(testInput)[:80]}: {error}")
        unexpectedFailures += 1


#f2's randomized fuzz testing
#generates 100 random password names and then checks for exceptions


for i in range(100):
    length = random.randint(0, 100)
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&* "
    testInput = "".join(random.choices(characters, k=length))
    testInput = random.choice([testInput, testInput + "_hash", testInput + "_file", None, 12345, [testInput]])
    try:
        result = scanner.isValidPasswordName(testInput)
        print(f"Test {i + 1}: Input: {repr(testInput)[:80]} | Result: {result}")
        if not isinstance(result, bool):
            print("MISMATCH: Expected a boolean")
            unexpectedFailures += 1
        elif isinstance(testInput, str) and ("_hash" in testInput or "_file" in testInput) and result != False:
            print("MISMATCH: Forbidden pattern was accepted")
            unexpectedFailures += 1
    except Exception as error:
        print(f"Test {i + 1}: ERROR with input {repr(testInput)[:80]}")
        print(f"Exception: {error}")
        unexpectedFailures += 1




#function 3: scanner.isValidKey()
#tests normal, invalid, empty, and long inputs

print("\n=== Function 3: isValidKey() ===")
print("\nManual tests:")

keyInputs = ["secret_key", "tls.crt", "username", "", 1234567, None, ["key"], "K" * 10000, "private_key", "SECRET_KEY"]
expectedResults = [True, True, False, False, False, False, False, False, True, False]


for i in range(len(keyInputs)):
    testInput = keyInputs[i]
    expected = expectedResults[i]
    try:
        result = scanner.isValidKey(testInput)
        print(f"Input: {repr(testInput)[:80]} | Result: {result}")
        if result != expected:
            print(f"MISMATCH: Expected {expected}")
            unexpectedFailures += 1
    except Exception as error:
        print(f"ERROR with input {repr(testInput)[:80]}: {error}")
        unexpectedFailures += 1


#3 randomized fuzz testing
#generates 100 random key names and checks for exceptions



for i in range(100):
    length = random.randint(0, 100)
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&* "
    testInput = "".join(random.choices(characters, k=length))
    testInput = random.choice([testInput, testInput + "_key", testInput + ".crt", None, 12345, [testInput]])
    try:
        result = scanner.isValidKey(testInput)
        print(f"Test {i + 1}: Input: {repr(testInput)[:80]} | Result: {result}")
        if not isinstance(result, bool):
            print("MISMATCH: Expected a boolean")
            unexpectedFailures += 1
        elif isinstance(testInput, str) and ("key" in testInput or "crt" in testInput) and result != True:
            print("MISMATCH: Recognized key pattern was rejected")
            unexpectedFailures += 1
    except Exception as error:
        print(f"Test {i + 1}: ERROR with input {repr(testInput)[:80]}")
        print(f"Exception: {error}")
        unexpectedFailures += 1



#function 4: scanner.checkIfValidSecret()
#tests normal, invalid, empty, and long inputs

print("\n========== Function 4: checkIfValidSecret() ==========")
print("\nManual tests:")

secretInputs = ["abc123", "password123", "", "a", "ab", "  secretValue  ", 1234567, None, ["secret"], "S" * 10000]
expectedResults = [True, True, False, False, False, True, False, False, False, True]


for i in range(len(secretInputs)):
    testInput = secretInputs[i]
    expected = expectedResults[i]
    try:
        result = scanner.checkIfValidSecret(testInput)
        print(f"Input: {repr(testInput)[:80]} | Result: {result}")
        if result != expected:
            print(f"MISMATCH: Expected {expected}")
            unexpectedFailures += 1
    except Exception as error:
        print(f"ERROR with input {repr(testInput)[:80]}: {error}")
        unexpectedFailures += 1

#4 randomized fuzz testing
#generates 100 random configuration values and then checks for exceptions

for i in range(100):
    length = random.randint(0, 100)
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&* "
    testInput = "".join(random.choices(characters, k=length))
    testInput = random.choice([testInput, "undefined", "unset", "ab", "", "  abc123  ", None, 12345, [testInput]])
    try:
        result = scanner.checkIfValidSecret(testInput)
        print(f"Test {i + 1}: Input: {repr(testInput)[:80]} | Result: {result}")
        if not isinstance(result, bool):
            print("MISMATCH: Expected a boolean")
            unexpectedFailures += 1
        elif testInput in ("undefined", "unset", "ab", "") and result != False:
            print("MISMATCH: Invalid value was accepted")
            unexpectedFailures += 1
    except Exception as error:
        print(f"Test {i + 1}: ERROR with input {repr(testInput)[:80]}")
        print(f"Exception: {error}")
        unexpectedFailures += 1



#function 5: scanner.checkIfValidKeyValue()
#tests valid key patterns, invalid types, empty, and long inputs

print("\n========== Function 5: checkIfValidKeyValue() ==========")
print("\nManual tests:")

keyValueInputs = [("-----BEGIN CERTIFICATE-----", True), ("-----BEGIN RSA PRIVATE KEY-----", True), ("randomText123", False), ("", False), (1234567, False),
    (None, False), (["key"], False), ("-----begin certificate-----", False), ("A" * 10000, False), ("prefix-----BEGIN CERTIFICATE-----suffix", True)]

for testInput, expected in keyValueInputs:
    try:
        result = scanner.checkIfValidKeyValue(testInput)
        print(f"Input: {repr(testInput)[:80]} | Result: {result} | Expected: {expected}")
        if result != expected:
            print("MISMATCH: Result was different from expected")
            unexpectedFailures += 1
    except Exception as error:
        print(f"ERROR with input {repr(testInput)[:80]}: {error}")
        unexpectedFailures += 1

#5 randomizd fuzz testing
#generates 100 random values with key patterns and invalid types

print("\nRandomized tests for function 5:")
for i in range(100):
    length = random.randint(0, 100)
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&* "
    testInput = "".join(random.choices(characters, k=length))
    testInput = random.choice([testInput, testInput + "-----BEGIN CERTIFICATE-----", testInput + "-----BEGIN RSA PRIVATE KEY-----", None, 12345, [testInput]])
    try:
        result = scanner.checkIfValidKeyValue(testInput)
        print(f"Test {i + 1}: Input: {repr(testInput)[:80]} | Result: {result}")
        if not isinstance(result, bool):
            print("MISMATCH: Expected a boolean")
            unexpectedFailures += 1
        elif isinstance(testInput, str) and ("-----BEGIN CERTIFICATE-----" in testInput or "-----BEGIN RSA PRIVATE KEY-----" in testInput) and result != True:
            print("MISMATCH: Recognized key header was rejected")
            unexpectedFailures += 1
    except Exception as error:
        print(f"Test {i + 1}: ERROR with input {repr(testInput)[:80]}")
        print(f"Exception: {error}")




#function 6: scanner.scanUserName()
#tests username fields with valid, invalid, empty, and random values

print("\n========== Function 6: scanUserName() ==========")
print("\nManual tests:")

userInputs = [("username", ["student123"], ["student123"]), ("user", ["abc123", "undefined"], ["abc123"]), ("user_email", ["abc123"], []), ("admin_user", ["", "ab", "abc"], ["abc"]),
    ("USERNAME", ["  Admin  "], ["  Admin  "]), ("password", ["abc123"], []), ("user", [12345, None, "validUser"], ["validUser"]), ("user", [], []),
    ("user", ["unset", "12345"], ["12345"]), (12345, ["abc123"], [])]

for keyName, valueList, expected in userInputs:
    try:
        result = scanner.scanUserName(keyName, valueList)
        print(f"Key: {repr(keyName)} | Values: {repr(valueList)[:80]} | Result: {result}")
        if result != expected:
            print(f"MISMATCH: Expected {expected}")
            unexpectedFailures += 1
    except Exception as error:
        print(f"ERROR with key {repr(keyName)}: {error}")
        unexpectedFailures += 1

#6 randomized fuzz testing
#generates 100 random username fields and configuration values

print("\nRandomized tests for function 6:")
for i in range(100):
    length = random.randint(0, 100)
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&* "
    testInput = "".join(random.choices(characters, k=length))
    keyName = random.choice(["username", "user_email", "admin_user", "password", testInput, None, 12345])
    valueList = random.choice([[testInput], ["undefined", testInput], [12345, None, testInput], [], ["ab", testInput]])
    try:
        result = scanner.scanUserName(keyName, valueList)
        print(f"Test {i + 1}: Key: {repr(keyName)} | Values: {repr(valueList)[:80]} | Result: {repr(result)[:80]}")
        if not isinstance(result, list):
            print("MISMATCH: Expected a list")
            unexpectedFailures += 1
        elif any(value not in valueList for value in result):
            print("MISMATCH: Returned value was not in the original list")
            unexpectedFailures += 1
        elif any(not scanner.checkIfValidSecret(value) for value in result):
            print("MISMATCH: Returned an invalid secret value")
            unexpectedFailures += 1
    except Exception as error:
        print(f"Test {i + 1}: ERROR with key {repr(keyName)}")
        print(f"Exception: {error}")




#function 7: scanner.scanPasswords()
#tests password fields with valid, invalid, empty, and random values

print("\n========== Function 7: scanPasswords() ==========")
print("\nManual tests:")

passwordScanInputs = [("password", ["abc123"], ["abc123"]), ("pwd", ["secret123"], ["secret123"]), ("password_hash", ["abc123"], []), ("password_file", ["abc123"], []),
    ("passwd", ["abc123", "undefined"], ["abc123"]), ("PASSWORD", ["  MySecret  "], ["  MySecret  "]), ("username", ["abc123"], []), ("password", [None, 12345, "validPass"], ["validPass"]),
    ("password", [], []), ("password", ["", "ab", "abc"], ["abc"])]

for keyName, valueList, expected in passwordScanInputs:
    try:
        result = scanner.scanPasswords(keyName, valueList)
        print(f"Key: {repr(keyName)} | Values: {repr(valueList)[:80]} | Result: {result}")
        if result != expected:
            print(f"MISMATCH: Expected {expected}")
            unexpectedFailures += 1
    except Exception as error:
        print(f"ERROR with key {repr(keyName)}: {error}")
        unexpectedFailures += 1

#7 randomized fuzz testing
#generates 100 random password fields and configuration values

print("\nRandomized tests for function 7:")
for i in range(100):
    length = random.randint(0, 100)
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&* "
    testInput = "".join(random.choices(characters, k=length))
    keyName = random.choice(["password", "pwd", "passwd", "password_hash", "username", testInput, None, 12345])
    valueList = random.choice([[testInput], ["undefined", testInput], [12345, None, testInput], [], ["ab", testInput]])
    try:
        result = scanner.scanPasswords(keyName, valueList)
        print(f"Test {i + 1}: Key: {repr(keyName)} | Values: {repr(valueList)[:80]} | Result: {repr(result)[:80]}")
        if not isinstance(result, list):
            print("MISMATCH: Expected a list")
            unexpectedFailures += 1
        elif any(value not in valueList for value in result):
            print("MISMATCH: Returned value was not in the original list")
            unexpectedFailures += 1
        elif any(not scanner.checkIfValidSecret(value) for value in result):
            print("MISMATCH: Returned an invalid secret value")
            unexpectedFailures += 1
    except Exception as error:
        print(f"Test {i + 1}: ERROR with key {repr(keyName)}")
        print(f"Exception: {error}")




#function 8: scanner.scanKeys()
#tests key fields with varying valid, invalid, empty, and random values

print("\n========== Function 8: scanKeys() ==========")
print("\nManual tests:")

keyScanInputs = [("secret_key", ["-----BEGIN CERTIFICATE-----"], ["-----BEGIN CERTIFICATE-----"]), ("tls.crt", ["-----BEGIN RSA PRIVATE KEY-----"], ["-----BEGIN RSA PRIVATE KEY-----"]), ("username", ["-----BEGIN CERTIFICATE-----"], []),
    ("secret_key", ["abc123"], []), ("secret_key", [], []), ("secret_key", [None, 12345], []), ("SECRET_KEY", ["-----BEGIN CERTIFICATE-----"], ["-----BEGIN CERTIFICATE-----"]),
    ("private_key", ["abc123", "-----BEGIN CERTIFICATE-----"], ["-----BEGIN CERTIFICATE-----"]), ("secret_key", ["-----begin certificate-----"], []), (12345, ["-----BEGIN CERTIFICATE-----"], [])]

for keyName, valueList, expected in keyScanInputs:
    try:
        result = scanner.scanKeys(keyName, valueList)
        print(f"Key: {repr(keyName)} | Values: {repr(valueList)[:80]} | Result: {result}")
        if result != expected:
            print(f"MISMATCH: Expected {expected}")
            unexpectedFailures += 1
    except Exception as error:
        print(f"ERROR with key {repr(keyName)}: {error}")
        unexpectedFailures += 1

#8 randomized fuzz testing
#generates 100 random key fields and certificate values

print("\nRandomized tests for function 8:")
for i in range(100):
    length = random.randint(0, 100)
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&* "
    testInput = "".join(random.choices(characters, k=length))
    keyName = random.choice(["secret_key", "tls.crt", "username", "private_key", testInput, None, 12345])
    valueList = random.choice([[testInput], ["-----BEGIN CERTIFICATE-----"], ["-----BEGIN RSA PRIVATE KEY-----", testInput], [None, 12345], [], ["-----begin certificate-----"]])
    try:
        result = scanner.scanKeys(keyName, valueList)
        print(f"Test {i + 1}: Key: {repr(keyName)} | Values: {repr(valueList)[:80]} | Result: {repr(result)[:80]}")
        if not isinstance(result, list):
            print("MISMATCH: Expected a list")
            unexpectedFailures += 1
        elif any(value not in valueList for value in result):
            print("MISMATCH: Returned value was not in the original list")
            unexpectedFailures += 1
        elif any(not scanner.checkIfValidKeyValue(value) for value in result):
            print("MISMATCH: Returned an invalid key value")
            unexpectedFailures += 1
    except Exception as error:
        print(f"Test {i + 1}: ERROR with key {repr(keyName)}")
        print(f"Exception: {error}")




#function 9: scanner.getItemFromSecret()
#tests some secret dictionaries, different positions, and invalid inputs

print("\n========== Function 9: getItemFromSecret() ==========")
print("\nManual tests:")

secretDictInputs = [({"user": (["student"], [], [])}, 0, {0: ("user", "student")}), ({"password": ([], ["abc123"], [])}, 1, {0: ("password", "abc123")}), ({"key": ([], [], ["certificate"])}, 2, {0: ("key", "certificate")}),
    ({}, 0, {}), ({"user": ([], [], [])}, 0, {}), ({"user": (["abc", "def"], [], [])}, 0, {0: ("user", "abc"), 1: ("user", "def")}), ({"user": (["abc"], [], [])}, 1, {}), ({"user": (["abc"], [], [])}, 2, {}),
    ({"user": (["abc"], [], [])}, 3, {}), ({"user": (["abc"], [], [])}, -1, {})]

for secretDict, position, expected in secretDictInputs:
    try:
        result = scanner.getItemFromSecret(secretDict, position)
        print(f"Input: {repr(secretDict)[:80]} | Position: {position} | Result: {result}")
        if not isinstance(result, dict):
            print("MISMATCH: Expected a dictionary")
            unexpectedFailures += 1
        if result != expected:
            print(f"MISMATCH: Expected {expected}")
            unexpectedFailures += 1
    except Exception as error:
        if position == 3 and isinstance(error, IndexError):
            print(f"EXPECTED EXCEPTION with position {position}: {error}")
            expectedExceptions += 1
        else:
            print(f"UNEXPECTED ERROR with position {position}: {error}")
            unexpectedFailures += 1

#9 randomized fuzz testing
#generates 100 random secret dictionaries and position values

print("\nRandomized tests for function 9:")
for i in range(100):
    length = random.randint(0, 30)
    characters = "abcdefghijklmnopqrstuvwxyz0123456789"
    testInput = "".join(random.choices(characters, k=length))
    secretDict = random.choice([{"user": ([testInput], [], [])}, {"password": ([], [testInput], [])}, {"key": ([], [], [testInput])}, {"user": ([testInput, "abc"], [], [])}, {}, {"user": ([], [], [])}])
    position = random.choice([0, 1, 2, 3, -1])
    try:
        result = scanner.getItemFromSecret(secretDict, position)
        print(f"Test {i + 1}: Input: {repr(secretDict)[:80]} | Position: {position} | Result: {repr(result)[:80]}")
        if not isinstance(result, dict):
            print("MISMATCH: Expected a dictionary")
            unexpectedFailures += 1
    except Exception as error:
        if position == 3 and isinstance(error, IndexError):
            print(f"Test {i + 1}: EXPECTED EXCEPTION with position {position}: {error}")
            expectedExceptions += 1
        else:
            print(f"Test {i + 1}: UNEXPECTED ERROR with position {position}: {error}")
            unexpectedFailures += 1




#function 10: scanner.getYAMLFiles()
#tests some valid directories, missing paths, and random file paths

print("\n========== Function 10: getYAMLFiles() ==========")
print("\nManual tests:")

yamlInputs = ["TEST_ARTIFACTS", ".", "missingFolder", "", "scanner.py", "TEST_ARTIFACTS/missingFolder", "TEST_ARTIFACTS/helm.values.yaml", "./TEST_ARTIFACTS", "../", None]

for testInput in yamlInputs:
    try:
        result = scanner.getYAMLFiles(testInput)
        print(f"Input: {repr(testInput)} | Files found: {len(result)}")
        if not isinstance(result, list):
            print("MISMATCH: Expected a list")
            unexpectedFailures += 1
        elif any(not (fileName.endswith(".yaml") or fileName.endswith(".yml")) for fileName in result):
            print("MISMATCH: Found a file without a YAML extension")
            unexpectedFailures += 1
    except Exception as error:
        if testInput is None and isinstance(error, TypeError):
            print(f"EXPECTED EXCEPTION with input {repr(testInput)}: {error}")
            expectedExceptions += 1
        else:
            print(f"UNEXPECTED ERROR with input {repr(testInput)}: {error}")
            unexpectedFailures += 1

#10 randomized fuzz testing
#generates 100 random directory paths and checks the returned YAML files

print("\nRandomized tests for function 10:")
for i in range(100):
    length = random.randint(0, 30)
    characters = "abcdefghijklmnopqrstuvwxyz0123456789_-/."
    testInput = "".join(random.choices(characters, k=length))
    testInput = random.choice([testInput, "TEST_ARTIFACTS", ".", "missingFolder", "scanner.py", "./TEST_ARTIFACTS", None])
    try:
        result = scanner.getYAMLFiles(testInput)
        print(f"Test {i + 1}: Input: {repr(testInput)[:80]} | Files found: {len(result)}")
        if not isinstance(result, list):
            print("MISMATCH: Expected a list")
            unexpectedFailures += 1
        elif any(not (fileName.endswith(".yaml") or fileName.endswith(".yml")) for fileName in result):
            print("MISMATCH: Found a file without a YAML extension")
            unexpectedFailures += 1
    except Exception as error:
        if testInput is None and isinstance(error, TypeError):
            print(f"Test {i + 1}: EXPECTED EXCEPTION with input {repr(testInput)}: {error}")
            expectedExceptions += 1
        else:
            print(f"Test {i + 1}: UNEXPECTED ERROR with input {repr(testInput)}: {error}")
            unexpectedFailures += 1




#a simple final fuzzing summary
#reports any expected exceptions and unexpected failures

print("\n========== Fuzzing Summary ==========")
print("Methods tested: 10")
print(f"Expected exceptions: {expectedExceptions}")
print(f"Unexpected failures: {unexpectedFailures}")

if unexpectedFailures > 0:
    print("Fuzzing completed with unexpected failures")
    raise SystemExit(1)
else:
    print("Fuzzing completed without unexpected failures")

