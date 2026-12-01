class Solution:
    def intToRoman(self, num: int) -> str:
        # This solution is only applicable to integers upto 3999, so this only solves the problem statement
        # What I am doing is creating a map with all the possible values to iterate through
        # So, basically, a lot of hardcoded values
        strs = ""
        dict_map = {"M":1000, "CM":900, "D":500, "CD":400, "C":100, "XC":90, "L":50, "XL":40, "X":10, "IX":9, "V":5, "IV":4, "I":1}

        for key, value in dict_map.items():
            div = num // value
            if div > 0:
                strs += key * div
                num -= (div * value)
        
        return strs
        