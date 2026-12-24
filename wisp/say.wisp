let a=read_lines()?
var s=a[0]
for k in range(parse_int(a[1])?){
print(s)
var t=""
var p=""
var c=0
for ch in chars(s){
if ch==p{c=c+1}else{
if c>0{t=t+str(c)+p}
p=ch
c=1
}
}
s=t+str(c)+p
}
