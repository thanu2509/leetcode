class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        res=[]
        for i in range(rowIndex+1):
            row=[1]
            result=1
            for j in range(1,i):
                result=result*(i-j+1)//j
                row.append(result)
            if i>0:
                row.append(1)
            res.append(row)
        return row
        