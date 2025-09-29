# Pick one question from timed_challenge.txt
# Paste the question as a comment below
"""
Remove Duplicates (Keep Order)
Return the values in the order they first appeared, without duplicates.
Input: ["apple", "banana", "apple", "kiwi", "banana"]
Output: ["apple", "banana", "kiwi"]
"""
# Set a timer for 30 minutes and complete the question!

def timed_challenge(items):
    seen = set()
    result = []
    for item in items: 
        if item not in seen:
            result.append(item)
            seen.add(item)
    return result

#example
print(timed_challenge(["apple", "banana", "apple", "kiwi", "banana"]))
# output should be ['apple', 'banana', 'kiwi']

"""
What data structure did you use and why?
    I used a set to track which items had already been seen and a list to store the
    results ni order. The set makes sure that we dont get any duplicates from the original input
    and the list ensures that the order of first appearance is maintained.

How did the time limit shape your dicision?
    Under time pressure, I went for the simplest approach. I though that a loop that would
    check each item against a set would be the most straight forward because it did not require
    any complex logic or additional libraries. Due to this I could test it quickly.

What trade-offs did you make under time pressure?
    I chose a straight forward approach that is easy to understand but is not the shortest or most memory efficient.
    Maintaining both a set and list uses more memory than other approaches, but it is reliable with correctness
    and preserves order which were the most important requirements of the activity. After thinking about it, after
    the time limit has passed, I could have used an dict or the function dict.fromkeys() to achieve the same result with 
    less memory usage.
"""