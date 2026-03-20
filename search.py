while True:
    internet = ["time is 9 pm", "date is xyz", "mango is fruit", "tiger is animal", "india is country from asia"]
    
    voice = input("Search: ")
    
    found = False   
    
    for i in internet:
        if voice in i:
            print(i)
            found = True   
            break          
    if not found:          
        print(f"{voice} not found on internet")


while True:
    internet = ["time is 9 pm", "date is xyz", "mango is fruit", "tiger is animal", "india is country from asia"]
    
    voice = input("Search: ")
    
    for i in internet:
        if voice in i:
            print(i)
            break
    else:
        print(f"{voice} not found on internet")
