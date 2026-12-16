dimensions = list(map(int,input().split()))
testcase1 = (max(dimensions[1], dimensions[3]) + (dimensions[0] + dimensions[2]))
testcase2 = (max(dimensions[0], dimensions[2])+(dimensions[1] + dimensions[3]))
if testcase1 < testcase2:
  print(2*(max(dimensions[1], dimensions[3]) + (dimensions[0] + dimensions[2])))
else:
  print(2*(max(dimensions[0], dimensions[2])+(dimensions[1] + dimensions[3])))
