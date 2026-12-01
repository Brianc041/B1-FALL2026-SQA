SQA Project Journal Fall 2026
Brian Carter

Nov. 18. 2026:
Activities:
-Initial Repo created w/ fubesec source uploaded
-github secret-scanning protection flagged potential API key in one of the provided YAML test files
-switched repo to private for now to complete initial upload.
-examined the source code for methods that would be suitable for fuzz testing.
-implemented and executed 100 randomized username test cases against isValidUserName()
-added exception handling to the randomized testing loop
-added comments to organize fuzz.py

Lessons Learned:
-learned github can flag potnetial personal credentials in uploaded files even when appearing in comments.
-improved my understanding of fuzz testing. 
-how try and excpet allow the testing script to handle errors and continue executing additional test cases instead of stopping.
-difference between field names and values in these config files and which check field names vs which check field values.

Nov. 31. 2026
Activities:
Completed fuzzing method 4 on the function checkIfValidSecret(), 
-completed fuzz testing for functions 5, 6, and 7
-ran 10 manual and 100 randomized tests for each function and began saving the results in fuzz_results.txt
-compared manual test outputs with expected results and there weren't any mismatches or exceptions.
-finished the initial fuzzing script for all 10 of my chosen functions
-ran a grand total 100 manual and 1000 randomized test cases and saved the outputs
-found exceptions in getItemFromSecret() and getYAMLFiles() when testing unsupported input values and reviewed the results to determine whether any of the exceptions indicate actual bugs

Lessons Learned:
-learned that generating random inputs doesn't guarantee thorough fuzz testing as of course the test inputs need to be chosen based on what each function actually checks.
-learned that a function returning True or False doesn't necessarily mean the test passed or failed since those could be expected outputs. To identify bugs more accurately I may have to to compare the results against the function's expected behavior and record any of the unexpected errors.
-learned i could test functions that take multiple arguments and return lists instead of just true or false for potentially better results dependent on circumstance
-how comparing actual results with expected results can help identify any of the potential bugs
-learned that including specific patterns and different data types in randomized tests can help test more of the function's logic
-that different Python functions can raise exceptions when given values outside their expected input types or ranges
-fuzz testing is way more useful when the inputs are designed to test different conditions within each function
-updated a signifcant chunk of fuzz.py to check expected results and track any unexpected failures
-added more varied randomized inputs to test different conditions within each function
-ran the completed fuzzer on all 10 methods and recorded 41 expected exceptions with no unexpected failures
-added a final testing summary so that the results easier to verify

Dec. 1. 2026:
-added forensic logging to 10 Python methods in scanner.py using Python's logging module.
-added #forensic modification comments to identify the changes made to the original code.
-configured the logger to record timestamps, input types, function results, and counts of detected values in forensic_log.txt.
-avoided recording actual passwords and secret values in the forensic logs.
-tested the modified methods using fuzz.py to check that the original functionality still worked.
-the final fuzzing run tested all 10 methods and reported 41 expected exceptions, 0 unexpected failures, and an exit code of 0.
-deleted the accumulated forensic log and generated a clean log from one complete fuzzing run.
-verified that all 10 modified methods produced forensic logging entries.
-some observations: The fuzzing tests found expected exceptions involving invalid dictionary positions and invalid directory path inputs. Adding logging did not introduce any unexpected failures into the existing tests.

Lessons learned: 
-i learned how logging can be added to existing code to record function activity without changing its original behavior. I also learned why it is important to avoid exposing sensitive information when recording forensic data. Running fuzz tests after modifying the functions helped me verify that the changes did not introduce additional failures.
-that fuzz testing can help identify how functions respond to unexpected inputs like incorrect data types, empty values, and invalid indexes.
-learned how to use Python's logging module to record when functions are called, the types of inputs they receive, and what results they should produce.
-forensic logging could make it easier to investigate program behavior without needing to modify its original functions.
-logging sensitive information can create additional security risks, so recording input types and counts is sometimes better than recording the actual values.
-learned that a function may produce an exception before reaching its completion log which can help identify where execution was interrupted.
-importance of regression testing after making any changes to alr existing code even when the changes are only intended to collect info.
-using a fixed random seed makes fuzz testing more reproducible because the same generated test inputs can be used across multiple runs.