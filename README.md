# word-counter

A tiny CLI tool that reads a text file and prints:
- Total word count
- Top 5 most common words

## Install

```bash
# Clone the repo
git clone <your-repo-url>
cd word-counter

# Create and activate a virtual environment
python -m venv venv

# On Mac/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

No external dependencies — uses the Python standard library only.

## Run

```bash
python wordcount.py yourfile.txt
```

## Example output

```
Word count: 342
Top 5 words:
  the: 28
  and: 19
  to: 17
  a: 14
  of: 12
```
