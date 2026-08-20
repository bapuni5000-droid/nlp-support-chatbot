from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Tiny training set for the demo; add real support examples before deployment.\nDATA=[
("password","How do I reset my password?"),("password","I forgot my password"),
("billing","Why was I charged twice?"),("billing","I have a billing problem"),
("refund","I want a refund"),("refund","Can I get my money back?"),
("shipping","Where is my order?"),("shipping","Track my delivery"),
("human","I need to talk to a human"),("human","Connect me to support")
]
labels=[x[0] for x in DATA]; texts=[x[1] for x in DATA]
vec=TfidfVectorizer(ngram_range=(1,2),lowercase=True)
X=vec.fit_transform(texts)
clf=LogisticRegression(max_iter=1000).fit(X,labels)
responses={
"password":"You can reset your password from Account > Security.",
"billing":"I can help investigate billing issues. Please provide the invoice number.",
"refund":"Refund requests can be reviewed by the billing team.",
"shipping":"Please provide your order number so we can check delivery status.",
"human":"I'll route this conversation to a human support agent."
}
def reply(text):
    intent=clf.predict(vec.transform([text]))[0]
    return responses[intent]
if __name__=="__main__":
    print("Support bot. Type 'quit' to exit.")
    while True:
        q=input("You: ")
        if q.lower()=="quit": break
        print("Bot:",reply(q))
