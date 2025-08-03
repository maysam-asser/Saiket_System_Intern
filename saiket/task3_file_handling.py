def find_and_replace(filename, word_to_find, word_to_replace):
    try:
        #reading the file
        with open(filename, 'r') as file:
             content = file.read()
        print("\nFile read successfully")

        #replacing the words
        if word_to_find in content:
            content = content.replace(word_to_find, word_to_replace)
            print(f"Replaced all'{word_to_find}' with '{word_to_replace}'.")
        else:
           print(f"Word'{word_to_find}' not found in file")
           return

      #saving the changes
        with open(filename, 'w') as file:
             file.write(content)
        print("Changes saved to file.")

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
         print(f"Unexpected error: {e}")

print("File Word Replacer")
file_name = input("Enter file name: ")
old_word = input("Enter word to find: ")
new_word = input("Enter word to replace with: ")
find_and_replace(file_name,old_word,new_word)
