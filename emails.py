"""
CP1404/CP5632 Practical
Emails
Estimate: 20 minutes
Actual:   25 minutes
"""

def main():
    """Store user emails and names in a dictionary."""
    email_to_name = {}
    email = input("Email: ").strip()
    while email != "":
        name = extract_name(email)
        confirm = input(f"Is your name {name}? (Y/n) ").strip().lower()
        if confirm not in ('', 'y', 'yes'):
            name = input("Name: ").title()
        email_to_name[email] = name
        email = input("Email: ").strip()

    print()  # blank line before output
    for email, name in email_to_name.items():
        print(f"{name} ({email})")


def extract_name(email):
    """Extract a name from the given email address."""
    prefix = email.split('@')[0]
    parts = prefix.replace('.', ' ').split()
    name = ' '.join(parts).title()
    return name


main()
