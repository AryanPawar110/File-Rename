import os as o


while True:

    file=input('ENTER PATH OF FILE-> ')
    print("TYPE 'EXIT' TO EXIT FROM PROGRAM")
    
    if(file=="EXIT"):
        break

    o.chdir(file)
    
    inp=input('ENTER NAME OF FILE WHOSE NAME HAS TO BE CHANGED-> ')
    out=input('ENTER NEW NAME OF FILE-> ')
    
    o.rename(inp,out)
    
    print('NAME CHANGED SUCCEFULLY!!')
