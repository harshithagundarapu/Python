   def convert(self, s, numRows):
        if numRows == 1:
            return s
        rows = [""] * numRows
        r = 0
        down = True
        for ch in s:
            rows[r] += ch
            if r == numRows - 1:
                down = False
            elif r == 0:
                down = True
            if down:
                r += 1
            else:
                r -= 1
        result = ""
        for row in rows:
            result += row
        return result
