for line in read_lines()?{
var n=parse_int(line)?
var o="{n} = "
var f=1
for p in range(2,n+1){
var c=0
while n%p==0{
n=n/p
c=c+1
}
if c>0{
if f==1{f=0}else{o=o+" * "}
o=o+str(p)
if c>1{o=o+"^{c}"}
}
}
print(o)
}
