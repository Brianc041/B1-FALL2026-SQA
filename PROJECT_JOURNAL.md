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