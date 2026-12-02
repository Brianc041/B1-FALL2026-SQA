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

Nov. 30. 2026
Activities:
Completed fuzzing method 4 on the function checkIfValidSecret(), 
-completed fuzz testing for functions 5, 6, and 7
-ran 10 manual and 100 randomized tests for each function and began saving the results in fuzz_results.txt
-compared manual test outputs with expected results and there weren't any mismatches or exceptions.
-finished the initial fuzzing script for all 10 of my chosen functions
-ran a grand total 100 manual and 1000 randomized test cases and saved the outputs
-found exceptions in getItemFromSecret() and getYAMLFiles() when testing unsupported input values and reviewed the results to determine whether any of the exceptions indicate actual bugs
-updated a signifcant chunk of fuzz.py to check expected results and track any unexpected failures
-added more varied randomized inputs to test different conditions within each function
-ran the completed fuzzer on all 10 methods and recorded 41 expected exceptions with no unexpected failures
-added a final testing summary so that the results easier to verify

Lessons Learned:
-learned that generating random inputs doesn't guarantee thorough fuzz testing as of course the test inputs need to be chosen based on what each function actually checks.
-learned that a function returning True or False doesn't necessarily mean the test passed or failed since those could be expected outputs. To identify bugs more accurately I may have to to compare the results against the function's expected behavior and record any of the unexpected errors.
-learned i could test functions that take multiple arguments and return lists instead of just true or false for potentially better results dependent on circumstance
-how comparing actual results with expected results can help identify any of the potential bugs
-learned that including specific patterns and different data types in randomized tests can help test more of the function's logic
-that different Python functions can raise exceptions when given values outside their expected input types or ranges
-fuzz testing is way more useful when the inputs are designed to test different conditions within each function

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
-updated the existing GitHub Actions workflow to automatically run fuzz.py when changes are pushed to the main branch and added a step to save the fuzzing results and forensic logs as artifacts
-I ran into an issue with the original requirements.txt file because one of the dependencies could not be installed in GitHub's environment
-troubleshooted the dependency issue by commenting out the full requirements installation and installing the packages needed for our fuzzing tests
-successfully ran the GitHub Actions workflow and verified that all steps completed and began saving screenshots showing actions run, fuzzing results, and forensic logging
-replaced a possible Grafana API token in the test artifacts and cleaned Git history before the push

Lessons learned: 
-i learned how logging can be added to existing code to record function activity without changing its original behavior. I also learned why it is important to avoid exposing sensitive information when recording forensic data. Running fuzz tests after modifying the functions helped me verify that the changes did not introduce additional failures.
-that fuzz testing can help identify how functions respond to unexpected inputs like incorrect data types, empty values, and invalid indexes.
-learned how to use Python's logging module to record when functions are called, the types of inputs they receive, and what results they should produce.
-forensic logging could make it easier to investigate program behavior without needing to modify its original functions.
-logging sensitive information can create additional security risks, so recording input types and counts is sometimes better than recording the actual values.
-learned that a function may produce an exception before reaching its completion log which can help identify where execution was interrupted.
-importance of regression testing after making any changes to alr existing code even when the changes are only intended to collect info.
-using a fixed random seed makes fuzz testing more reproducible because the same generated test inputs can be used across multiple runs.
-how github actions can automatically run tests whenever changes are pushed to a repository
-a python script working locally does not guarantee it will work in github actions because the environments can have different dependencies
-reading github actions error messages to figure out why a workflow failed
-learned how GitHub Actions can save test results and forensic logs as artifacts to review later




### Project Completion/Report:
All three main tasks: fuzz testing, forensic instrumentation, and continuous integration complete.

### Fuzz Testing:
I made fuzz.py to test 10 Python methods from the SLI-Kube project. Each method was tested with 10 manually selected inputs and 100 randomly generated inputs totaling 1,100 test cases. The final results included 41 expected exceptions and 0 unexpected failures. Of the 41 expected exceptions 20 were IndexError exceptions from getItemFromSecret and 21 were TypeError exceptions from getYAMLFiles. They occured when the methods received inputs they couldn't process. Since these exceptions were anticipated by the testing script they were recorded separately from unexpected failures. No unexpected failures were identified this shouldn't necessarily mean the methods are completely free of bugs.

### Forensic Instrumentation:
I modified 10 Python methods in scanner.py using Python's logging module. The modifications record timestamps, input types, function results, and counts of identified values. The added logging statements are marked with #forensic modification comments to seperate them from the original code. I generated forensic_log.txt to demonstrate the logging during execution.

### Continuous Integration:
Updated the existing github actions workflow to automatically execute fuzz.py whenever changes are pushed to the main branch. Encountered a dependency installation issue because the original requirements.txt contained a package version that could not be installed in GitHub's environment. After troubleshooting github actions completed successfully and uploaded the fuzzing results and forensic logs as artifacts.

I also saved the req. screenshots showing the fuzz testing results, forensic logging, and successful github actions execution as evidence of the completed work.

### Identifying Implementation:
fuzz.py contains the fuzz testing implementation for my 10 selected Python methods.
scanner.py contains the forensic logging modifications each marked with the added logging statements using preceding #forensic modification comments so they are easier to spot from the original code.
forensic_log.txt contains the records generated by the modified methods and results and fuzz_results.txt contains the outputs from the manual and randomized fuzz tests including expected exceptions and a final result summary.
.github/workflows/python.build.yml contains the continuous integration config that runs fuzz.py through GitHub Actions. screenshots/ contains screenshots showing the execution of fuzz testing, forensic logging, and continuous integration.



### Work/Result replication (in order):

1. Download or clone the GitHub repository and open the project folder in VS Code or another Python editor.
2. Set up a Python environment with the required dependencies. The packages used for testing can be found in .github/workflows/python.build.yml under the dependency installation step. I used an Anaconda environment named KUBESEC for local testing.
3. Open a terminal in the main project folder where `fuzz.py` and `scanner.py` are located.
4. Run `python fuzz.py` to execute the fuzz tests. The script tests 10 different Python methods using both manually selected and randomly generated inputs. Results will appear in terminal.
5. To save those results to a text file, run `python fuzz.py > fuzz_results.txt 2>&1`. This records the output in `fuzz_results.txt`, including the results of individual tests and the final summary.
6. After running the tests open `forensic_log.txt`. This file is generated by the logging statements added to `scanner.py` and records information such as when functions were called, the types of inputs received, and the results returned. The actual passwords and secret values are not recorded.
7. For the continuous integration open the repository on github and go to the actions tab. Select the sqa fuzz testing workflow and run it manually using run workflow. The workflow also runs automatically when changes are pushed to the main branch.
8. Once the GitHub Actions run finishes open the build job to view the results. The run fuzz testing step shows the test output, and the uploaded artifacts contain the fuzzing results and forensic logs. A successful run should display with a green checkmark of course.



### Three Things I Learned

One thing I found interesting about fuzz testing was that even though my tests produced 41 exceptions it didn't necessarily mean I had discovered 41 bugs which stressed how important it is to understand why a program fails rather than just straight up counting the errors.

Working w/ forensic logging helped me better understand how much information can be gathered about a program's execution without changing its functionality, especially when looking at the order of function calls and how different methods interact with each other.

I learned how fuzz testing, forensic logging, and continuous integration can work together to identify unusual behavior and also record what happened and make the testing process easily repeatable.




### Gen ai syllabus disclosure statement
Brian Carter would like to acknowledge the use of ChatGPT, a language model developed by OpenAI, in the preparation of this assignment. ChatGPT was used to help understand the original Python methods and determine their siutability for fuzz testing, brainstorm various fuzz testing input sets, assist with debugging fuzz.py and its syntax, and understand how to implement proper forensic logging in scanner.py. ChatGPT was also used to troubelshoot my actions workflow, interpret the mass testing results and exceptions. It was also used to troubleshoot an issue with githubs security scanning flagging a potential api key on provided source files.