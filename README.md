# Unit 4 Lab - Holiday Letter

## Background Story
Over the winter holidays, families send letters to the people they love, but the old family printing machine has a magical feature! 

Depending on the number of characters in each line, the text transforms in different ways. Your job is to help the family predict how their holiday letter will look after going through the printing machine.

---

## BRONZE TIER (Maximum 70%)

### Task
Read and display the contents of a holiday letter.

### Instructions
1. Create a `main()` function
2. Read the file `holiday_letter.txt`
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
2. Modify your `main()` function to write the transformed letter to a new file called `transformed_holiday_letter.txt`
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

## Input File: `holiday_letter.txt`

```
Dear Grandma and Grandpa,

The snow keeps falling on our street,
We hung the stockings by the fire,
Happy holidays from all of us!

Grandpa lit the fireplace tonight,
Cousins built a snowman,
We sipped cocoa by the tree
Snow fell all night long!
We baked gingerbread cookies all day,

Dad hung the sparkling lights
Mom sang carols in the kitchen,
Grandpa told us funny stories by the fire!

With warm wishes,
Love, Your Grandchild
```

---

## Output File: `teacher_output.txt`

```
dear grandma and grandpa,

The snow keeps falling on our street,
we hung the stockings by the fire,
HAPPY HOLIDAYS FROM ALL OF US!

GRANDPA LIT THE FIREPLACE TONIGHT,
cousins built a snowman,
We sipped cocoa by the tree
snow fell all night long!
We baked gingerbread cookies all day,

DAD HUNG THE SPARKLING LIGHTS
Mom sang carols in the kitchen,
Grandpa Told Us Funny Stories By The Fire!

WITH WARM WISHES,
Love, Your Grandchild
```
