import firebase_admin
from firebase_admin import credentials, messaging

cred = credentials.Certificate("service.json")
firebase_admin.initialize_app(cred)

FCM_TOKEN = "c7R_C2298kl1gIF95XBHQD:APA91bHhHf2bge7s47T1VVoIhij1CIl5M9M6UhjlNBBoqPJIgq43yxhkzQiOlJCopPJoDpmpogKPFoHT9ZyW4DZDLOhvvw51Zo-dGqvxl5pvKc89AIJZsy8"

message = messaging.Message(
    token=FCM_TOKEN,
    notification=messaging.Notification(
        title="TEST",
        body="Test push from Python",
    ),
)

try:
    response = messaging.send(message)
    print("SUCCESS:")
    print(response)

except Exception as e:
    print("ERROR:")
    print(type(e).__name__)
    print(e)