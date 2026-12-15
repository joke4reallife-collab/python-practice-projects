
class Attendee:
    # Class attribute
    total_registered = 0

    def __init__(self, name, email, phone, ticket_type):
        self.name = name
        self.email = email
        self.phone = phone
        self.ticket_type = ticket_type

        # Increment total registered attendees
        Attendee.total_registered += 1

    def __str__(self):
        return f"{self.name} ({self.email}) — {self.ticket_type}"

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "ticket_type": self.ticket_type
        }


class Session:
    def __init__(self, title, speaker, capacity):
        self.title = title
        self.speaker = speaker
        self.capacity = capacity
        self.attendees = []

    def __str__(self):
        return (
            f"{self.title} by {self.speaker} — "
            f"{len(self.attendees)}/{self.capacity} seats taken"
        )

    def is_full(self):
        return len(self.attendees) >= self.capacity

    def available_seats(self):
        return self.capacity - len(self.attendees)

    def add_attendee(self, attendee):
        # Reject duplicate registrations
        if attendee.email in self.attendees:
            print(f"Registration failed: {attendee.email} is already signed up.")
            return False

        # Reject registration if session is full
        if self.is_full():
            print(f"Registration failed: {self.title} is fully booked.")
            return False

        # Add attendee's email
        self.attendees.append(attendee.email)
        print(f"{attendee.name} successfully registered for {self.title}.")
        return True

    def remove_attendee(self, email):
        if email in self.attendees:
            self.attendees.remove(email)
            return True

        return False


# Testing Phase 1

attendee1 = Attendee(
    "Amara Okafor",
    "amara@email.com",
    "08012345678",
    "VIP"
)

attendee2 = Attendee(
    "Tunde Adewale",
    "tunde@email.com",
    "08098765432",
    "Regular"
)

session1 = Session("Intro to AI", "Dr. Bello", 2)

print("ATTENDEE DETAILS")
print(attendee1)
print(attendee2)

print("\nATTENDEE DICTIONARY")
print(attendee1.to_dict())

print("\nTOTAL REGISTERED ATTENDEES:")
print(Attendee.total_registered)

print("\nSESSION REGISTRATION")
session1.add_attendee(attendee1)
session1.add_attendee(attendee2)

print("\nSESSION DETAILS")
print(session1)

print("\nAVAILABLE SEATS:")
print(session1.available_seats())

print("\nREMOVING ATTENDEE")
print(session1.remove_attendee("amara@email.com"))

print("\nUPDATED SESSION DETAILS")
print(session1)
