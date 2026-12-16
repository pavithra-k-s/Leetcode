class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x: x[1],reverse = True)
        total =0
        for x in boxTypes:
            take=min(x[0],truckSize)
            total+= take * x[1]
            truckSize-= take
            if truckSize==0:
                break
        return total  

        