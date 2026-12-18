class Solution:
    
    def isAnagram(self, s: str, t: str) -> bool:
        def dic_maker(word):
            seen = {}
            for i in word:
                if i not in seen:
                    seen[i] = 1
                else:
                    seen[i] += 1
            return seen
            
        
        w1 = dic_maker(s)
        w2 = dic_maker(t)

        print(w1,w2)

        if w1 == w2:
            return True
        else:
            return False