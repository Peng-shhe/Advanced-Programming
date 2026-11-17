import os,datetime

class File:
    
    def __init__(self,filepath):
        self.filepath = filepath
        
    def getDir(self):
        dir = os.path.dirname(self.filepath)
        return dir
    
    def getFilename(self):
        filename = os.path.basename(self.filepath)
        return filename
    
    def getFileSize(self):
        File_Size = os.path.getsize(self.filepath)
        return File_Size
    
    def getDateTimeCreation(self):
        datetime_creation = os.path.getctime(self.filepath)
        return datetime_creation
    
    def getDateTimeAccess(self):
        datetime_access = os.path.getatime(self.filepath)
        return datetime_access
    
    def getDateTimeModification(self):
        datetime_modification = os.path.getmtime(self.filepath)
        return datetime_modification
    
    
    pass