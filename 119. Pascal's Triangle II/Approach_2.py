class Solution:
    def getRow(self, rowIndex):
        row = [1]
        for i in range(rowIndex):
            newrow = [1]
            for j in range(len(row) - 1):
                newrow.append(row[j] + row[j+1])
            newrow.append(1)
            row = newrow

        return row