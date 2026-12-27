skills = ["Python", "AWS", "SQL", "Docker"]
status = 200


del skills[1]


def process_data():
    pass


match status:
    case 200:
        print("Success")
    case 400:
        print("Bad Request")
    case 404:
        print("Not Found")
    case _:
        print("Unknown Status")
