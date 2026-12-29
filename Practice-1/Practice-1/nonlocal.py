# def outer():
#     name = "Basnt"
#     def inner():
#         nonlocal name #function bhitra ko ni function ma gayera changes lyauxa.
#         name ="Sandhya"
#     inner()
#     print(name)
# outer()

def outer():
    x = 10
    def inner():
         nonlocal x
         x =20
    inner()
    print (x)

outer ()
