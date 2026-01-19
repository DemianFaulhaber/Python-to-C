from fileReader import reader
import ast

class typesDetector:
    def __init__(self, filePath: str) -> None:
        self.filePath = filePath
        self.reader = reader(filePath)

    
    def detectTypes(self):
        assigns = self.reader.disectAssigns()

        assignations = []

        if not assigns:
            print("No assignments found.")

        for asign in assigns:
            try:
                name = asign.targets[0].id if hasattr(asign.targets[0], 'id') else str(asign.targets[0])
                val = asign.value.value if hasattr(asign.value, 'value') else asign.value
                
                if type(val) == str and len(val) == 1:
                    assignations.append((name, 'char', f"\'{val}\'"))
                else:
                    assignations.append((name, type(val).__name__, val))
            except Exception as e:
                print(f"Error processing assignment: {e}")
                print(f"Assignment data: {ast.dump(asign)}")

        return assignations

        


if __name__ == "__main__":
    detector = typesDetector("./helloworld.py")
    vars = detector.detectTypes()
    print(vars)