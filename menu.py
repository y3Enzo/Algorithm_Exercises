import importlib # Importing the importlib library

def main():
    while True:
        n = int(input("\nWhich question to test? (0 to exit): "))
        if n == 0: # If the user's answer is 0, the program terminates
            break
        
        match n: # Match case for the exercise folder
            case number if number >= 00 and number <= 16: folderName = r"01 - Basic Sequences"
            case number if number >= 17 and number <= 25: folderName = r"02 - Basic Conditions"
            case number if number >= 26 and number <= 37: folderName = r"03 - Compound Conditions"
            case number if number >= 38 and number <= 55: folderName = r"04 - Repetitions while"
            case number if number >= 56 and number <= 60: folderName = r"05 - While with Flag"
            case number if number >= 61 and number <= 63: folderName = r"06 - Repetition with do while"
            case number if number >= 64 and number <= 70: folderName = r"07 – Repetition with for"
            case number if number >= 71 and number <= 85: folderName = r"08 - Vectors"
            case number if number >= 86 and number <= 94: folderName = r"09 - Procedures"
            case number if number >= 95 and number <= 100: folderName = r"10 - Functions"

        try: # Try executing that block of commands
            if n > 9:
                module = importlib.import_module(f"{folderName}.exercise_{n}") # Import this file as a module
                getattr(module, f"exercise_{n}")() # Calls the function in module
            else:
                module = importlib.import_module(f"{folderName}.exercise_0{n}")
                getattr(module, f"exercise_0{n}")()
        except Exception: # If an error occurs in the block of commands, the next block will be executed
            print("[!] Question not found or execution error.")
            
            # Explain the error
            """ What error? If it's not a missing file, invalid input or some broken code during execution, i have no idea. Maybe the error was in line 4, where n variable could receive the value of a string
                After ask to Brunno, i know that the error was the path to the module... """
    
main()