# Unit 3 Lab - Summer Camp Letter

## Background Story
Campers at Sunny Pines Summer Camp have been writing letters home to their families, but the camp's ancient printing machine has a quirky feature! Depending on the number of characters in each line, the text transforms in different ways. Your job is to help the campers predict how their letters will look after going through the printing machine.

---

## BRONZE TIER (Maximum 70%)

### Task
Read and display the contents of a Christmas letter.

### Instructions
1. Create a `main()` function
2. Read the file `camp_letter.txt`
3. Print the entire contents to the console

### Expected Output
The program should display the original letter exactly as written in the file.

---

## SILVER TIER (Maximum 85%)

### Task
Build on Bronze by creating a transformation function and displaying transformed results.

### Instructions
1. **Complete everything from Bronze Tier first**
2. Create a function called `transform_line(line: str) -> str` that:
    - Count the number of characters in the line (no space or \n)
   - Returns the line in **UPPERCASE** if the number of characters is divisible by 5
   - Returns the line in **lowercase** if the number of characters is divisible by 7
   - Returns the line in **Title Case** if the number of characters is divisible by BOTH 5 AND 7
     - **Title Case** means the first letter of each word is capitalized (like a book title)
     - Example: `"hello world"` becomes `"Hello World"` Note: this is just an example of how it looks like! 
   - Returns the line **unchanged** otherwise
3. In your `main()` function, process each line through `transform_line()`
4. Print the transformed letter to the console

### Expected Output
The program should display the letter with transformations applied to each line.

---

## GOLD TIER (Maximum 100%)

### Task
Build on Silver by writing the transformed letter to a new file.

### Instructions
1. **Complete everything from Bronze and Silver Tiers first**
2. Modify your `main()` function to write the transformed letter to a new file called `transformed_camp_letter.txt`
3. After writing the file, print a success message to the console

---

## Reminders: ##
* Don't forget header comments with your name!
* Make sure your code has IPO comments in the correct places
* Make sure all functions have type annotations AND proper docstrings
* Read through all of the lab expectations before you start
* Start with Bronze. Then if you're ready, move onto Silver or Gold!

## Submission Instructions ##
- Submit your .py file as unit3_lab_tier.py (e.g., unit3_lab_gold.py)

---

## Starter Code (All Tiers)

```python
"""
ADD HEADER COMMENTS
"""


# TODO - SILVER TIER: Create this function
def transform_line(line): # Add type annotation
    """
    TODO: Add docstrings
    """
    
    pass  # Remove this when you add your code


def main():
    # TODO: write your IPO for all tiers here
    pass


if __name__ == "__main__":
    main()
```

---

## Input File: `camp_letter.txt`

```
Dear Mom and Dad,

Camp is so much fun this summer!
I have made so many new friends here.
Our cabin is right beside the big lake,
We go swimming every single morning.
The counselors are really nice and funny,

We roasted marshmallows around the campfire!
Yesterday we hiked up to the waterfall.
We are doing arts and crafts every day,
I painted a picture just for you both.
Remember to write me back real soon!

On Friday night we have a talent show,
Everyone is practicing their acts now.
I learned to paddle a canoe by myself,
And caught a fish down by the old dock.
Sunny Pines is the best camp ever!

With love and sunshine,
Your Camper
```

---

## Output File: `teacher_output.txt`

```
Dear Mom and Dad,

CAMP IS SO MUCH FUN THIS SUMMER!
i have made so many new friends here.
Our cabin is right beside the big lake,
we go swimming every single morning.
THE COUNSELORS ARE REALLY NICE AND FUNNY,

We Roasted Marshmallows Around The Campfire!
yesterday we hiked up to the waterfall.
WE ARE DOING ARTS AND CRAFTS EVERY DAY,
I painted a picture just for you both.
remember to write me back real soon!

On Friday Night We Have A Talent Show,
everyone is practicing their acts now.
I learned to paddle a canoe by myself,
AND CAUGHT A FISH DOWN BY THE OLD DOCK.
Sunny Pines Is The Best Camp Ever!

WITH LOVE AND SUNSHINE,
Your Camper
```
