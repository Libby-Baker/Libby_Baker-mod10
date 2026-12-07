# Both the ipynb file and the py file are the same, please choose only one file to submit
# # MCON 141 — Strings and Lists Homework
# YOUR NAME HERE : Libby Baker
#
# Homework | Target: 120 minutes for a proficient student
#
# Work progressively. The final problems combine earlier skills in new ways.
#
# - Use Python 3 in Pyzo or IDLE.
# - Save and submit this completed .py file. Write explanations and observed test results in comments. Run each exercise and test your code. In Pyzo, use the # %% cell markers to run sections individually.
# - Use the methods and programming constructs already taught in class.
# - Expected outputs are examples, not implementation solutions.

# ## Reference — tools you already know
#
# - s[0], s[-1], len(s): First character, last character, length (check for empty input before indexing)
# - for ch in s, in: Visit characters; test membership (substring in a string, whole element in a list)
# - s.lower(), s.upper(), s.strip(): Return normalized text; save the result if needed
# - s.count(x), s.find(x): Count nonoverlapping occurrences; first index or -1
# - s.replace(old, new): Return text with replacements
# - s.split(): Return a list of whitespace-separated words
# - " / ".join(words): Return a string from a list of strings
# - items.append(x), items.remove(x), items.clear(): Modify a list; remove only an existing item
# - len(items), items[i], for item in items: Count, access and visit list elements
#
# Strings cannot be changed in place. Lists can. Assignment binds a variable to an object; reassignment does not change the old object. Use familiar functions, parameters, returns, loops, decisions and accumulators. No new Python features are needed. Punctuation remains part of a word unless the question explicitly says otherwise.
#
# For each programming problem:
# - Identify input and output.
# - Trace a small example by hand.
# - Write a short plan in the provided Markdown cell.
# - Implement and test your code.

# %%
# ## 1. Warm-up: repair a label — 10 min
#
# Problem
#
# Given label = "  ROOM-7  ", create a cleaned lowercase label, replace the hyphen with a space, and display the first and last characters and the length of the final label. Also display the original label unchanged.
#
# Expected behavior
#
# Final label: room 7; first: r; last: 7; length: 6.

# Your plan / explanation
#
# - Input: '  ROOM 7  "
# - Output:'room 7'
# - Approach: strip, lower, replace, print 0, -1, print len

label = "  ROOM-7  "
# Your code here
def repair_label(label):
    label = label.strip().lower().replace('-', ' ')
    return label

# Add and run your own tests here.

print(label)
label = (repair_label(label))
print(f"Final label: {label}; first: {label[0]}; last: {label[-1]}; length: {len(label)}. ")


# %%
# ## 2. Inspect a message — 10 min
#
# Problem
#
# Write inspect_message(text) to return the index of the first ! and the number of ? characters. Return both values.
#
# Expected behavior
#
# "Hi?! Really?" → (3, 2); "Hello" → (-1, 0).

# Your plan / explanation
#
# - Input: text
# - Output: Location of fiRST ! and amount of ?s
# - Approach: .find !, .count ?, return find and count

def inspect_message(text):
    bang = text.find('!')
    questions = text.count('?')
    return bang, questions

text1 = "Hi?! Really?"
text2 = "Hello"
text3 = "Mazal Tov!! When did this happen? Was it a boy or a girl?"

# Add and run your own tests here.
print(inspect_message(text1))
print(inspect_message(text2))
print(inspect_message(text3))


# %%
# ## 3. Build a display label — 15 min
#
# Problem
#
# Write make_label(text) to split a phrase into words, convert each word to uppercase, collect the converted words in a new list, and return a string with  /  between words. Do not change the original text.
#
# Expected behavior
#
# "  blue   sky " → "BLUE / SKY"; "" → "".

# Your plan / explanation
#
# - Input: phrase
# - Output: PHRASE
# - Approach: new_phrase = .split, for each string, append upper version to new list, then "/".join


def make_label(text):
    new_phrase = text.split()
    text_list = []
    for word in new_phrase:
        text_list.append(word.upper())
    new_string = "/".join(text_list)
    return new_string


# Add and run your own tests here.

phrase = 'She sells seashells by the seashore'
print(make_label(phrase))

# %%
# ## 4. Count words with a particular beginning — 15 min
#
# Problem
#
# Write count_starting(words, letter) to count nonempty words whose first character matches the given letter, ignoring case. The letter argument is always one character.
#
# Expected behavior
#
# ["Apple", "", "ant", "pear"], "A" → 2; [], "a" → 0.

# Your plan / explanation
#
# - Input: ["Apple", "", "ant", "pear"], 'A' (and 'a') / ["Henry", "Max", "", Harry", "Albert", "Hal", "Davy", "hen", "rooster", "hi"], 'h' / [""], 'e' / [], 'e'
# - Output: 2 / 5 / 0 / 0
# - Approach: Start a count; Go through each word in the input; If the first letter (index[0]) matches the letter, add to the counter; return counter

def count_starting(words, letter):
    counter = 0
    for word in words:
        if len(word) > 0:
            if word[0].lower() == letter.lower():
                counter += 1
    return counter


# Add and run your own tests here.
print(count_starting(["Apple", "", "ant", "pear"], 'A'))
print(count_starting(["Apple", "", "ant", "pear"], 'a'))
print(count_starting(["Henry", "Max", "", "Harry", "Albert", "Hal", "Davy", "hen", "rooster", "hi"], 'h'))
print(count_starting([""], 'e'))
print(count_starting([], 'e'))

# %%
# ## 5. Find the shortest eligible word — 15 min
#
# Problem
#
# Write shortest_eligible(words) to return the shortest word containing at least three characters. Keep the first in a tie. Return an empty string if none qualify.
#
# Expected behavior
#
# ["I", "garden", "cat", "dog"] → "cat"; ["a", "to"] → "".

# Your plan / explanation
#
# - Input: ["I", "garden", "cat", "dog"] / ["a", "to"]
# - Output: "cat" / ""
# - Approach: make an empty string to return. Go through the words in the lsit. while the string is empty, the string can be reassigned to any word that is at least 3. Else, a string with at least three characters and is less than the string reassigns the string. Return the string. If nothing qualifies, an empty string will be returned.

def shortest_eligible(words):
    eligible = ""
    for word in words:
        if eligible == "":
            if len(word) >= 3:
                eligible = word
            else:
                continue
        else:
            if len(word) >= 3 and len(word) < len(eligible):
                eligible = word
    return eligible


# Add and run your own tests here.

print(shortest_eligible(["I", "garden", "cat", "dog"]))
print(shortest_eligible(["a", "to"]))

# %%
# ## 6. Debug a word cleaner — 15 min
#
# Problem
#
# The function should return a new list containing lowercase versions of all nonempty cleaned entries. Run the buggy code. Record expected and actual output, trace the variables using print or Pyzo, explain the cause, and correct it. Test an empty list too.
#
# Expected behavior
#
# [" A ", " ", " B "] → ["a", "b"].
# Actual output is ['a', '', 'b']
# The issue is with entry.strip(). The output of the meathod doesn't get stored anywhere. Meanwhile, the next commands are looking at the value of entry which itself has not changed. In the case of the entry with the empty quotes, there is still a space in the empty quotes, so it passes the condition entry != "". When printing all of the strings print with their spaces. As a fix, I reassigned each entry to be the original entry, stripped


# Your plan / explanation
#
# - Input: [" A ", " ", " B "] / []
# - Output: ["a", "b"] / []
# - Approach: create an empty list to accumulate valid entries. Go through each string of the input list, strip it, and append valid entries to the new list. Return new list

def clean_entries(entries):
    result = []
    for entry in entries:
        entry = entry.strip()
        if entry != "":
            result.append(entry.lower())
    return result

print(clean_entries([" A ", " ", " B "]))

# Add and run your own tests here.

print(clean_entries([]))

# %%
# ## 7. Create a guest list without duplicates — 20 min
#
# Problem
#
# Write unique_guests(text) to split a whitespace-separated string of names, normalize each to lowercase, and return a list containing each name only once, in first-appearance order. Use membership and append.
#
# Expected behavior
#
# "Mia Ava MIA Leo ava" → ["mia", "ava", "leo"]; "" → [].

# Your plan / explanation
#
# - Input: 'Dan Ann Jack Mack' / 'Dan Ann Jack Ann Mack Jack'
# - Output: ['dan', 'ann', 'jack', 'mack'] / ['dan', 'ann', 'jack', 'mack']
# - Approach: Split text into a list. Create a new, empty list to hold final guests. Go through the split list. If the name, in lowercase, is already in the guest list, skip it. If it's not in the guest list, normalize it poperly and append it to the final guest list.

def unique_guests(text):
    old_guest_list = text.split()
    guest_list = []
    for guest in old_guest_list:
        if guest.lower() in guest_list:
            continue
        else:
            guest = guest.lower()
            guest_list.append(guest)
    return guest_list


# Add and run your own tests here.

print(unique_guests('Dan Ann Jack Mack'))
print(unique_guests('Dan Ann Jack Ann Mack Jack'))




#  8. Build a guest-list report — 20 min
#
# Problem
#
# Write main() to repeatedly ask for a guest list until it contains at least one name. Call your unique_guests function. Ask for a one-character initial (repeat until the stripped input has length 1). Call count_starting and shortest_eligible using the unique list. Display the unique names joined with commas, the number of unique guests, the count matching the initial, and the shortest eligible name (or a clear message if none). Test with two different inputs, including invalid input.
#
# Expected behavior
#
# Names: Mia Ava MIA Leo; initial: m → mia, ava, leo; total 3; matching 1; shortest eligible mia.

# Your plan / explanation
#
# - Input:  Mia Ava MIA Leo; initial: m
# - Output: mia, ava, leo; total 3; matching 1; shortest eligible mia.
# - Approach: Ask for names, run unique guest list, store output, ask for an initial, call count starting using the inpuuted initial and the guest list. Call shortest eligible using the guest list. Join and print the the guest list as a string using commas. Print the number of guests, the number of guests with matching initials, and the guest with the shortest eleigible name if there is one.

def main():
    while True:
        guest_list = input("Please enter the names of your guests: ")
        if len(guest_list.strip()) > 0:
            break
    while True:
        initial = input("Please enter an intial: ")
        if len(initial.strip()) == 1:
            initial = initial.strip()
            break
    final_guest_list = unique_guests(guest_list)
    matching = count_starting(final_guest_list, initial)
    eligible = shortest_eligible(final_guest_list)
    if eligible == "":
        eligible = "There were no eligible names"
    guest_string = ", ".join(final_guest_list)
    print(f"{guest_string}; total: {len(final_guest_list)}; matching: {matching}; Shortest eligible: {eligible} ")


# Uncomment when ready:
main()

# Add and run your own tests here.

# Invalid input repromts. Tested with non-eligible names. Tested with matching names.

# How much time did you spend on this topic ? About 2 hours
# How do you feel about the topic of Strings ? I feel pretty comfortable

