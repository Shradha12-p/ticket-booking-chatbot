# ticket-booking-chatbot
The Ticket Booking Chatbot is an intelligent, interactive virtual assistant designed to simplify the process of booking tickets for movies, events, travel, and more. It provides a user-friendly conversational interface, allowing users to search for available shows or trips, select seats, check schedules, and make secure bookings in real-time. 


Url to run : http://127.0.0.1:5000



This project is a Flask-based Ticket Booking Chatbot that uses Natural Language Processing (NLP) concepts to interact with users in a conversational way. The chatbot is trained on a set of predefined intents stored in the intents.json file.

🔹 Key Features:

Interactive Chatbot UI built using HTML, CSS, and JavaScript.

Flask Backend for handling user queries and responses.

Predefined Intents stored in intents.json for ticket booking, cancellations, availability, greetings, etc.

Machine Learning Model trained using bag-of-words and neural networks (via TensorFlow/Keras or Scikit-learn).

JSON-based Training Data makes it easy to extend the chatbot by adding new intents.

Dynamic Responses to simulate a real conversation with the user.


🔹 Workflow:

1. User interacts with the chatbot through a web interface.


2. The Flask server receives the input message.


3. The model classifies the input text into one of the predefined intents from intents.json.


4. The chatbot responds with the most appropriate answer stored in the dataset.



🔹 Use Cases:

Ticket booking inquiries (bus, train, or event).

Ticket cancellation or refund status.

Providing schedules, pricing, and availability.

Answering general FAQs like greetings, thanks, or goodbye.



---

