# TymeBlocker

TymeBlocker is a simple Python script to help you easily plan time block your day.

## How To Use

To use TymeBlocker, clone the repo and run Python on the `main.py` file.

You will be first asked how many hours you plan to work for.

```text
How much time are you working today? (Ex: 1h30m): 4h30m
```

Provide a time that's similar to the example given.
Next, you will be shown the number one, here you will build an numbered list of items.
Enter the hours and minutes for the item, using the same format as the first prompt, but be sure to make a space after the before typing the name of the item.
Once done, hit enter, and you will see the next number in the sequence.
Keep going until you have used all your allocated time, or hit Enter to stop, and any remaining time left will be saved.

**Ex:** Entering the first item.

```text
1. 1h30m Room cleaning
```

Once done, a file called `timeblock.md` will be saved in your home directory.
In it, you will see the numbered list you created with the time allocated for the item and its name.
At the bottom, you will also see any remaining time left that you did not use.

```markdown
# Time Block Plan

1. 1h30m Room cleaning

Time left: 2h 30m
```

Every time you run the script, this file will be overwritten.
So, if you want to archive the contents of this file, do so before you run the script.