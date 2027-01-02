class Solution:
    def secondHighest(self, s: str) -> int:

        set1 = set()
        for ch in s:
            if ch.isdigit():
                set1.add(int(ch))
        
        if len(set1) < 2 :
            return -1
        largest = -1
        secondlargest = -1
        
        for element in set1:
            if element > largest :
                secondlargest = largest
                largest = element
            elif element < largest and element > secondlargest:
                secondlargest = element
        return secondlargest


            
        

        