"""Write the entry text: a complete Node program (main.mjs) that
deduplicates a CSV file. The program itself is the judged entry."""

import os

PROGRAM = r'''import{readdirSync,readFileSync,writeFileSync}from'node:fs';
// Whole-line dedupe: header once, first occurrence of each data row
// kept in order. One indexOf scan + Set lookup per row; no line array.
const f=readdirSync('/input').find(n=>n.endsWith('.in'));
let s=readFileSync('/input/'+f,'utf8');
// Ignore one trailing blank line; an interior empty row is kept once.
if(s.endsWith('\n\n')||s.endsWith('\n\r'))s=s.slice(0,-1);
else if(s.endsWith('\n\r\n'))s=s.slice(0,-2);
// Header not in Set (a data row equal to it is kept); CRLF CR is not
// row content, and every output line ends in LF.
let nl=s.indexOf('\n');if(nl<0)nl=s.length;
let e=nl;if(e>0&&s[e-1]=='\r')e--;
let out=s?s.slice(0,e)+'\n':'',seen=new Set();
for(let i=nl+1;i<s.length;i=nl+1){
  nl=s.indexOf('\n',i);if(nl<0)nl=s.length; // last row may lack \n
  e=nl;if(e>i&&s[e-1]=='\r')e--;
  const r=s.slice(i,e),n=seen.size;seen.add(r);
  if(seen.size>n)out+=r+'\n';
}
writeFileSync('/output/'+f.slice(0,-3)+'.out',out);
'''


def main() -> None:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
