def count_words_in_file():
    raw_input = input("Enter the name of the text file: ")
    filename = raw_input.strip().strip('"') 

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            words = content.split()
            print(f"The file '{filename}' contains {len(words)} words.")

    except FileNotFoundError:
        print(f"Error: Could not find the file at: {filename}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    count_words_in_file()