class Kudos:
    _id = 1

    def __init__(self, sender, receiver, message):
        self.id = Kudos._id
        Kudos._id += 1
        self.sender = sender
        self.receiver = receiver
        self.message = message
        self.is_visible = True

    def to_dict(self):
        return {
            "id": self.id,
            "sender": self.sender,
            "receiver": self.receiver,
            "message": self.message,
            "is_visible": self.is_visible
        }
