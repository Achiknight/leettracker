class Solution:
    def getRow(self, numRows: int) -> list[list[int]]: 
        tri = [[1]]

        for _ in range(numRows):
            row = []
            temp = [0] + tri[-1] + [0]

            for i in range(len(tri[-1])+1):
                row.append(temp[i]+temp[i+1])
            tri.append(row)
        return tri[-1]