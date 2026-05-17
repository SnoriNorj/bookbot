
import sys 
from stats import num_string_text, num_of_characters,sorted_dictionary

def main():
  if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
  path_to_file = sys.argv[1]
  with open(path_to_file) as f:
     file_contents = f.read()
  word_count = num_string_text(file_contents)
  print("============ BookBot ===============")
  print(f"Analyzing book found at {path_to_file}")
  print("-------------WordCount---------------")
  print(f"Found {word_count} total words")
  print("--------- Character Count ------------")
  char_count = num_of_characters(file_contents)
  sorted_list = sorted_dictionary(char_count)
  for thing in sorted_list:
    if thing["char"].isalpha():
      print(f"{thing['char']}: {thing['num']}")
  print(f"\n =========== END =============")

main()