class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        #MY IMPLEMENTATION (Time inefficiency problem) - 
        #result = []

        #for i in range(len(strs)):
        #    found = False
        #    current = sorted(strs[i])

        #    for j in range(len(result)):
        #        if current == sorted(result[j][0]):
        #            result[j].append(strs[i])
        #            found = True
        #            break

        #    if found == False:
        #        result.append([strs[i]])

        #return result
        
        result = {}

        for i in range(len(strs)):
            key = "".join(sorted(strs[i]))

            if key in result:
                result[key].append(strs[i])
            else:
                result[key] = [strs[i]]

        return list(result.values())

