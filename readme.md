# Python to C transpiler / Python compiler

## Summary

### Main idea

The final goal is to be able to **compile complete python projects** and being able to insert chunks of C code directly into python code.

### How to

I'm focussing on the idea that C is already a compilable language. And python basically is C for dummies (No offense, I think that's great

## Why

A random saturday a friend ask me for help to understand python, in just like seven hours he was already doing actual things. He understood loops, types (python weird understandment of them), variables, vectors and conditionals. Of course he wasn't a developer in a day, but that made me think, why non tech users shouldn't be available to write fast software? What if someone who has never wrote a single line of code could be the next Linus Torvalds that just never tried to? 

Then I decided to think into a utility for thec users, and almos instantly I thought about the slow that is coding on compiled languages vs interpeted ones, so what if you could have both things? U don't need your code to work the fastest possible, but being able to just reset the thing is glorious. I use python a lot like a kind of super bash, makes everything a lot easier.

## Infra first idea

I decided that small steps would be the best idea here, so making the first simple goal to just simply take a .py file and return a .c file. This would be limited by the idea that it can't support any python libraries or basically anything imported, why? Because the next step is to add bassically a library slicer, ignoring everything that is unused and just transpiling the needed things plus storing allready transpiled the most used python libraries, getting the full C version of this libraries. Making possible to just short the compiling process. 

I will use as main language python. Why? because I have <a link="https://docs.python.org/es/3.8/library/ast.html">ast</a>, that basically makes half of the works by it self. Hopefully I will migrate this half development to this new kind of **proto languaje** where I could use both C and python, so I could borrow the ast and continue with C. That seems like just the logical path. 

### Main issues to start with:


1. Memory
2. Types

I should manage to just solve this before starting to do anything.

- Memory:
I will integrate a Scope Based memory manager, basically if you dont explicitely write that you don't want something to get free when is out of scope just freeing it when it does. For the first prototipe I will basically not add any secure measurment or the option to make something persistent.

- Types:
I will basically made a del of the var before something gets a type reasigned and let it be created as new.

### Example of what it should do on the 0.1v 

**Python:**
```python
string = "hello world"
print(string)
```

**C:**
```c
#include <stdio.h>
#include <string.h>

int main() {
    
    char string[20] = "hello world";
    printf("%s", string);

    return 0;
}
```


