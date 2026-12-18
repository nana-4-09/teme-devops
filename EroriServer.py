mesaje=[
    "INFO Joc pornit",
    "ERROR Conexiune pierduta",
    "ERROR Lume indisponibila"
]
nr=0;

for i in mesaje:
    if(i.startswith("ERROR ")):
        print(i)
        nr+=1

print(f"{nr} erori gasite")