import sys
if len(sys.argv)!=3:
    principle=10000
    time=2
    rate=2
else:
  principle =int(sys.argv[1])
  time = int(sys.argv[2])
  rate =int(sys.argv[3])
si = (principle * time * rate)/100
print(si)
    