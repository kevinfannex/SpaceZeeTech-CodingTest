def canFinish(numCourses, prerequisites):
    graph = [[] for _ in range(numCourses)]
    for dest, src in prerequisites:
        graph[src].append(dest)

    visited = [0] * numCourses  

    def dfs(course):
        if visited[course] == 1:  
            return False
        if visited[course] == 2:
            return True

        visited[course] = 1
        for neighbor in graph[course]:
            if not dfs(neighbor):
                return False
        visited[course] = 2
        return True

    for c in range(numCourses):
        if not dfs(c):
            return False
    return True

numCourses = int(input("Enter number of courses: "))

print("Enter prerequisites pairs in the format 'a b' meaning you must take course b before course a.")
print("Enter one pair per line. When done, enter an empty line.")

prerequisites = []
while True:
    line = input()
    if line.strip() == "":
        break
    pair = list(map(int, line.split()))
    if len(pair) != 2:
        print("Invalid input. Please enter exactly two integers separated by space.")
        continue
    prerequisites.append(pair)

result = canFinish(numCourses, prerequisites)
print("Can finish all courses:" , result)
