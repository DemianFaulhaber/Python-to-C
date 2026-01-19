import ast
from fileReader import reader
from typesDetector import typesDetector

class expTranslator:
    def __init__ (self, filepath:str) -> None:
        self.filepath = filepath
        self.reader = reader(filepath)

    typesToCParameter = {
        'string': 's',
        'int': 'd',
        'float': 'f',
        'char': 'c'
    }

    def parseExp(self):
        # Por ahora voy a limitarlo a que traduzca simplemente un print, eventualmente creare una especie de diccionario

        exps = self.reader.disectExps()
        translations = []

        for exp in exps:
            expValue = exp.value
            funcName = expValue.func.id if hasattr(expValue.func, 'id') else str(expValue.func)
            args = expValue.args
            if args and hasattr(args[0], 'value'):
                translations.append((funcName, 'const', args[0].value))
            if args and hasattr(args[0], 'id'):
                translations.append((funcName, 'var', args[0].id))
        
        return translations
    
    def asignVars(self):
        detector = typesDetector(self.filepath)
        FileVars = detector.detectTypes() 
        LocalVals = self.parseExp()
        varsDic = {}
        for vals in LocalVals:
            if vals[1] == 'var':  
                for var in FileVars:
                    if var[0] == vals[2]: 
                        varsDic[var[0]] = var[1]  
            
        return varsDic
    
    def translateExp(self):
        exps = self.parseExp()
        vars_info = self.asignVars()
        translatedExps = []
        for exp in exps:
            if exp[0] != 'print':
                print(f"Función {exp[0]} no soportada")
            else:
                if exp[1] == 'const':
                    translatedExps.append(f'printf("{exp[2]}\\n");')
                elif exp[1] == 'var':
                    var_name = exp[2]
                    var_type = vars_info.get(var_name, 'str') 
                    c_format = self.typesToCParameter.get(var_type, 's')
                    translatedExps.append(f'printf("%{c_format}\\n", {var_name});')
        
        return translatedExps
        


    
if __name__ == "__main__":
    translator = expTranslator("./helloworld.py")
    translations = translator.translateExp()
    print(translations)