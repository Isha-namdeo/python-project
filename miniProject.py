# email extractor using split function
def Email_Extractor():
    email=input("Enter Your Email")

    if "@" in email:
        parts=email.split("@")

        username=parts[0]
        domain=parts[1]

        print("Email Details")
        print("Username",username)
        print("Domain",domain)

    else:
        print("Invalid Email Details")


Email_Extractor()

