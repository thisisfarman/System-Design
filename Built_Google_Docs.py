from abs import ABC,abstractmethod
class DocumentElement(ABC):
    @abstractmethod
    def render(self):
        pass
    
class TextElement(DocumentElement):
    def __init__(self,text):
        self.text=text
    def render(self):
        return self.text

class ImageElement(DocumentElement):
    def __init__(self,image):
        self.image=image
        
    def render(self):
        return f"[Image:{self.image}]"

class newLineElement(DocumentElement):
    def render(self):
        return '\n'
    
class Document:
    def __init__(self):
        self.document_elements=[]
        
    def add_element(self,element):
        self.document_elements.append(element)
    def render(self):
        result=""
        for element in self.document_elements:
            result+=element.render()
        return result

class persistence(ABC):
    @abstractmethod
    def save(self,data):
        pass

class FileStorage(persistence):
    def save(self,data):
        try:
            with open("document.txt",'w') as file:
                file.write(data)
            print('document saved')
        except IOError:
            print('failed')
            
class DBStorage(persistence):
    def save(self,data):
        pass

class TabSpaceElement(DocumentElement):
    def render(self):
        return '\t'
class DocumentEditor:
    def __init__(self,document,storage):
        self.document=document
        self.storage=storage
        self.render_document=""
    def add_text(self,text):
        self.document.add_element(TextElement(text))
        
    def add_new_line(self,image):
        self.document.add_element(newLineElement())
    def add_image(self,image):
        self.document.add_element(ImageElement(image))
    def render_document(self):
        if not self.render_document:
            self.render_document.add_element(TabSpaceElement)  
        return self.render_document
    def save_document(self):
        self.storage.save(self.render_document())
    
if __name__=='__main__':
    document=Document()
    storage=FileStorage()
    editor = DocumentEditor(document, persistence)  
    editor.add_text("Hello, world!")
    
    editor.add_new_line()
    editor.add_text("This is a real-world document editor example.")
    editor.add_new_line()
    editor.add_tab_space()
    editor.add_text("Indented text after a tab space.")
    editor.add_new_line()
    editor.add_image("picture.jpg")
    print(editor.render_document())
    editor.save_document()        
