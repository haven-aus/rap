import random
import streamlit as st


def shuffle(paragraph, words):
  redo = True
  attempts = 0
  while redo:
    redo = False
    random.shuffle(words)
    for word in words:
      position = words.index(word) % 5
      for line in paragraph:
        if word in line and line.index(word) == position:
          redo = True
    # Safety check to prevent an infinite loop if duplicate words are entered
    attempts += 1
    if attempts > 1000:
      break
  return words


st.title("Super Dyslexpert Rap Shuffle Supreme")
st.write("Enter 10 unique words below, separated by spaces or new lines.")

# Replaces the 10 input() calls with a single text box
user_input = st.text_area("I LOVE YOUUUUU", height=150)

if st.button("Generate"):
  # Splits the input by any whitespace (spaces, tabs, or enters)
  x = user_input.split()

  if len(x) != 10:
    st.error(f"Please enter exactly 10 words (you currently have {len(x)}).")
  elif len(set(x)) != 10:
    st.warning("Duplicate words detected! Please use 10 unique words.")
  else:
    nested = [[], [], []]

    for i in range(4):
      words = shuffle(nested[0], x[:5]).copy()
      nested[0].append(words)

    for i in range(4):
      words = shuffle(nested[1], x[5:]).copy()
      nested[1].append(words)

    for i in range(2):
      words = shuffle(nested[2], x).copy()
      nested[2].append(words[:5])
      nested[2].append(words[5:])

    # Format the output cleanly for the browser
    output_lines = []
    for paragraph in nested:
      for line in paragraph:
        output_lines.append(" ".join(line))
      output_lines.append("")  # Adds the blank line between paragraphs

    final_text = "\n".join(output_lines)

    # st.code() displays the result in a clean box with a built-in "Copy" button
    st.subheader("Result:")
    st.code(final_text, language=None)
