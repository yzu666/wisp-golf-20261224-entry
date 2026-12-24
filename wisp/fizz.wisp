let a=read_lines()?
for i in range(1,parse_int(a[0])?+1){
var o=""
for r in slice(a,1){
let d=parse_int(slice(r,0,1))?
if i%d==0{o=o+slice(r,2)}
}
print(if o==""{str(i)}else{o})
}
