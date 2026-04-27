file=open("sample.txt","r") # open the file in read mode    
content=file.read() # read the content of the file  
file.close() # close the file
print(f'content of "sample.txt" is: {content}') # print the content of the file
