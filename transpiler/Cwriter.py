from exptransalator import expTranslator
from typesDetector import typesDetector

class writer:
    def __init__(self):
        self.code = ""
        self.exec = expTranslator("./helloworld.py")
        self.vars_info = typesDetector("./helloworld.py").detectTypes()

    def expChunk(self):
        exps = self.exec.translateExp()
        commands = []
        expChunk = ""
        for exp in exps:
            commands.append(f'{exp}')

        expChunk = "\n".join(commands)

        return expChunk

    def varsChunk(self):
        #por ahora voy a tratar a los strings como char var[x] en lugar de char*
        #esto es simplemente por facilidad para prototipar
        var_declarations = []
        for vals in self.vars_info:
            if(vals[1] == 'str'):
                var_declarations.append(f'char {vals[0]}[] = "{vals[2]}";')
            else:
                var_declarations.append(f'{vals[1]} {vals[0]} = {vals[2]};')
        return "\n".join(var_declarations)

    def transpile(self):
        
        
        self.code = '''
            #include <stdio.h>
            #include <string.h> //debería hacer esto condicional más adelante
            
            int main() {
                ''' + self.varsChunk() + '''
                ''' + self.expChunk() + '''
                return 0;
            }
        '''

    def get_code(self):
        self.transpile()
        return self.code

if __name__ == "__main__":
    writer_instance = writer()
    code = writer_instance.get_code()
    print(code)