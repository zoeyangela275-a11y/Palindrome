def isPalindrome(string):
    left_pos = 0
    right_pose = len(string) - 1
    while right_pose >= left_pose:
        if not string[left_pose] == string[right_pose]
            return False
        left_pose = left_pose+1
        right_pose = right_pose-1
    return True
print("Is this a Palindrome?") 
print(isPalindrome('malayalam'))        