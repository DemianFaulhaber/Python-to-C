from exptransalator import expTranslator

class writer:
    def __init__(self):
        self.code = ""
        self.exec = expTranslator("./helloworld.py")

    def transpile(self):
        exps = self.exec.translateExp()
        commands = []
        expChunk = ""
        for exp in exps:
            commands.append(f'    {exp}')

        expChunk = "\n".join(commands)
        
        self.code = '''
        #include <stdio.h>

        int main() {
            ''' + expChunk + '''
            return 0
        }

            '''

    def get_code(self):
        self.transpile()
        return self.code

if __name__ == "__main__":
    writer_instance = writer()
    code = writer_instance.get_code()
    print(code)