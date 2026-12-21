Project 02: Number Guessing Game & Word Counter
Description
This beginner-friendly Python command-line application combines a number guessing game with a file-based word counter. Users can play the game or count the words, characters, and lines in a text file.
Features
Number Guessing Game
- Generates a random number between 1 and 100.
- Lets the user guess until the correct number is found.
- Gives hints: "Too low" or "Too high".
- Counts and displays the number of attempts.
- Validates input and handles invalid entries.
File-Based Word Counter
- Reads a text file specified by the user.
- Counts the total number of words.
- Counts characters, including spaces.
- Counts the number of lines.
- Handles missing files and file-reading errors.
Technologies and Python Concepts
- Python 3
- random and pathlib modules
- Functions and while loops
- Conditional statements (if, elif, else)
- User input and type conversion
- Exception handling (try and except)
- File handling and string methods
Requirements
- Python 3.10 or newer
- No external libraries are required.
How to Run
1. Install Python 3.10 or newer.
2. Download project02_guessing_game_word_counter.py.
3. Open a terminal in the folder containing the Python file.
4. Run:
python project02_guessing_game_word_counter.py
How to Use
Number Guessing Game
1. Select option 1 from the menu.
2. Enter a whole number between 1 and 100.
3. Follow the hints until you guess correctly.
4. The program displays the number of attempts.
Word Counter
1. Create a text file, for example sample.txt, in the same folder as the Python program.
2. Add some text and save the file.
3. Select option 2 from the program menu.
4. Enter sample.txt when asked for the file name.
5. The program displays the word, character, and line counts.
Example Text File
You can create sample.txt with this content:
Python is easy to learn.
I am practising file handling.
Author
Python Internship – Project 02
