def solve(i, j, n, m, path):
    if i == n-1 and j == m-1:      
        print(path)
        return
    
    if j+1 < m: solve(i, j+1, n, m, path + "r")  
    if i+1 < n: solve(i+1, j, n, m, path + "d")  


solve(0, 0, 2, 3, "")  

