import ast

class reader:
    def __init__(self, filePath: str) -> None:
        self.filePath = filePath

    def read(self):
        with open(self.filePath, 'r', encoding='utf-8') as file:
            fileContent = file.read()
        return ast.parse(fileContent)
    
    def disectAssigns(self):
        astTree = self.read()
        exp = []
        for nodo in astTree.body:
            if isinstance(nodo, ast.Assign):
                exp.append(nodo)
        return exp
    
    def disectExps(self):
        astTree = self.read()
        exp = []
        for nodo in astTree.body:
            if isinstance(nodo, ast.Expr):
                exp.append(nodo)
        return exp
    
if __name__ == "__main__":
    readerInstance = reader("./helloworld.py")
    astTree = readerInstance.read()
    for nodo in astTree.body:
        if isinstance(nodo, ast.Expr):
            print(f"es una expreción {ast.dump(nodo)}")
        elif isinstance(nodo, ast.Assign):
            print(f"es una asignacion {ast.dump(nodo)}")