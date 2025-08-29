# Motivational quote to add
quote = "\n\nRemember Carolyne: You can achieve anything you set your mind to! "

# Ask the user for the input file name
filename = input("Hi Carolyne! Enter the name of the file you want to read: ")

try:
    # Try to open the file for reading
    with open(filename, "r") as file:
        content = file.read()
    
    # Modify the content: add a greeting and the motivational quote
    modified_content = f"Hello Carolyne! Here's your file content:\n\n{content}{quote}"

    # Create a new file with modified content
    new_filename = "carolyne_" + filename
    with open(new_filename, "w") as file:
        file.write(modified_content)

    print(f"All done, Carolyne! Your new file '{new_filename}' has been created with a motivational message!")

except FileNotFoundError:
    print(f"Oops! The file '{filename}' does not exist. Please check the name.")
except IOError:
    print(f"Sorry, Carolyne! There was a problem reading or writing the file.")
