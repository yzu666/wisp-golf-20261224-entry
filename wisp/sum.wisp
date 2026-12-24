var s=0
var b=0
for x in read_lines()?{
match parse_int(x){
ok(n)=>{s=s+n}
err(_)=>{b=b+1}
}
}
print("{s} {b}")
