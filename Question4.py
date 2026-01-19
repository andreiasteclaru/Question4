#This code is for Palindrome


def isPalindrome(word: str) -> bool:
    if len(word) <= 1:
        return True

    if word[0] != word[-1]:
        return False

    return isPalindrome(word[1:-1])



print(isPalindrome("pop"))       
print(isPalindrome("rotator"))   
print(isPalindrome("hello"))     
print(isPalindrome("a"))         
print(isPalindrome(""))          
