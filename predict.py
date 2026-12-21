
import pickle

# Load trained model
with open("scamshield_model.pkl", "rb") as file:
    model = pickle.load(file)

print("================================")
print("       SCAMSHIELD AI")
print("================================")

while True:
    message = input("\nEnter a message (or type exit): ")

    if message.lower() == "exit":
        print("Thank you for using ScamShield AI!")
        break

    prediction = model.predict([message])[0]

    print("\nDetection Result:")

    if prediction == "Scam":
        print("WARNING! This message may be a SCAM!")
    else:
        print("This message appears SAFE.")

    print("--------------------------------")
