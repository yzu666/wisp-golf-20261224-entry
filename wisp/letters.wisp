var m={}
for c in chars(lower(read_input()?)){
if is_letter(c){m=update(m,c,0,fn(n){n+1})}
}
let e=sort_by(entries(m),fn(x){x[0]})
for x in sort_by(e,fn(x){0-x[1]}){
print("{x[0]} {x[1]}")
}
