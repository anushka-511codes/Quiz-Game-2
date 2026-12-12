Question=[
    { 
        "question": "what is capital of Australia?",
        "options": ["sydney", "melbourne", "canberra"],
        "answer": "3"
    },
    {
        "question": "what is capital of Morocco?",
        "options": ["rabat", "casablanca", "marrakech"],
        "answer": "1"
    },
    {
        "question": "what is capital of South Korea?",
        "options": ["seoul", "busan", "incheon"],
        "answer": "1"
      
    },
    {
        "question": "what is capital of Peru?",
        "options": ["Cusco", "Lima", "trujillo"],
        "answer": "2"

    },
    {
       "question": "what is capital of Kenya?",
       "options": ["nairobi", "mombasa", "nakuru"],
       "answer": "1"
    },
    {
       "question": "what is capital of Sweden?",
       "options": ["malmo", "gothenburg", "Stockholm"],
       "answer": "3"
    },
   {
        "question": "what is capital of Thailand?",
        "options": ["phuket", "chiang mai", "Bangkok"],
        "answer": "3"
    },

   {
        "question": "what is capital of Egypt?",
        "options": ["Cairo", "Alexandria", "Giza"],
        "answer": "1"
    },
   {
        "question": "what is capital of Argentina?",
        "options": ["Buenos Aires", "Cordoba", "Rosario"],
        "answer": "1"
    },
   {
        "question": "what is capital of Poland?",
        "options": ["gdansl", "Warsaw", "gdansk"],
        "answer": "2"
    },

]

score=0
for i in Question:
    print(i["question"])
    print("1.", i["options"][0])
    print("2.", i["options"][1])
    print("3.", i["options"][2])

    answer=input("enter your answer (1/2/3):")

    if i["answer"]==answer:
        print("correct answer!")
        score+=1
    else:
        print("Wrong answer!","correct answwer is:", i["options"][int(i["answer"])-1])
print("your final score is:", score)