
def get_response(message):

    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! Welcome to Healthcare Chatbot. How can I help you?"

    elif "fever" in message:
        return "Fever can have different causes. Monitor your symptoms, rest and drink fluids. Consult a healthcare professional if you feel unwell or symptoms persist."

    elif "headache" in message:
        return "Headaches can have several causes. Rest and stay hydrated. Seek medical advice if the headache is severe or unusual."

    elif "cold" in message:
        return "A common cold is usually caused by a virus. Rest and drink fluids. Consult a healthcare professional if symptoms worsen."

    elif "cough" in message:
        return "A cough can have different causes. Monitor your symptoms and consult a healthcare professional if it persists or breathing becomes difficult."

    elif "doctor" in message:
        return "Please consult a qualified healthcare professional for medical advice."

    elif "thank" in message:
        return "You're welcome! Take care of your health."

    else:
        return "Sorry, I don't have reliable information about this. Please consult a healthcare professional."
