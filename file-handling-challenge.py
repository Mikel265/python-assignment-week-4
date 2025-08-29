# file_challenge.py

# -----------------------------
# File Read & Write Challenge 
# -----------------------------
def file_read_write_challenge(input_file, output_file):
    """
    Reads content from input_file,
    modifies it (converts to uppercase),
    and writes it into output_file.
    """
    try:
        with open(input_file, "r") as infile:
            content = infile.read()

        # Modify content (you can change this logic)
        modified_content = content.upper()

        with open(output_file, "w") as outfile:
            outfile.write(modified_content)

        print(f" Modified content has been written to {output_file}")

    except FileNotFoundError:
        print(f" Error: The file '{input_file}' was not found.")
    except PermissionError:
        print(f" Error: You don’t have permission to read/write this file.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")


# ------------------------
# Error Handling Lab
# ------------------------
def error_handling_lab():
    """
    Asks the user for a filename and
    attempts to read it with error handling.
    """
    filename = input("Enter the filename to read: ")

    try:
        with open(input . txt, "r") as f:
            print("\n File content:\n")
            print(f.read())
    except FileNotFoundError:
        print(f" Error: The file '{input . txt}' does not exist.")
    except PermissionError:
        print(f" Error: You don’t have permission to open '{input . txt}'.")
    except Exception as e:
        print(f" Unexpected error: {e}")


# ------------------------
# Main Program Entry Point
# ------------------------
if __name__ == "__main__":
    # Run file read & write challenge
    file_read_write_challenge("input.txt", "output.txt")

    # Run error handling lab
    error_handling_lab()
print ("input . txt file created")