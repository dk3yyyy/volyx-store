"""Customer accounts, password handling and account validation."""
import hashlib
import secrets

from models import digits_only, numeric_field_format_ok


def hash_password(password, salt):
    """Hash a password with its salt."""
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 100_000).hex()


def password_error(password, confirm):
    """Return a password problem, or None."""
    if len(password) < 8:
        return "Use at least 8 characters for your password."
    if password != confirm:
        return "The two passwords don't match. Type the same password in both boxes."
    return None


def email_error(email):
    if "@" not in email or "." not in email.split("@")[-1]:
        return "Enter an email like name@example.com."
    return None


def registration_error(username, name, email, password, confirm):
    """Return the first registration problem, or None."""
    if not name.strip():
        return "Add your full name."
    problem = email_error(email)
    if problem:
        return problem
    if not 3 <= len(username) <= 20:
        return "Usernames are 3 to 20 characters long."
    for character in username:
        if not (character.isalnum() or character == "_"):
            return "Usernames can only use letters, numbers and underscores."
    return password_error(password, confirm)


def profile_error(name, email, account_number, sort_code):
    """Return a profile problem, or None."""
    if not name.strip():
        return "Add your full name."
    problem = email_error(email)
    if problem:
        return problem
    if account_number.strip() or sort_code.strip():
        if not numeric_field_format_ok(account_number) or len(digits_only(account_number)) != 8:
            return "Account numbers are 8 digits, e.g. 12345678."
        if not numeric_field_format_ok(sort_code) or len(digits_only(sort_code)) != 6:
            return "Sort codes are 6 digits, e.g. 12-34-56."
    return None


class User:
    def __init__(self, username, password, name, email, address=""):
        self.username = username
        self.name = name.strip()
        self.email = email.strip()
        self.address = address.strip()
        self.account_number = ""
        self.sort_code = ""
        self.orders = []
        self.set_password(password)

    def set_password(self, password):
        # Passwords are stored as salted PBKDF2 hashes, not plain text.
        self._salt = secrets.token_hex(16)
        self._password_hash = hash_password(password, self._salt)

    def check_password(self, password):
        return secrets.compare_digest(hash_password(password, self._salt), self._password_hash)

    def first_name(self):
        return self.name.split()[0]

    def short_name(self):
        parts = self.name.split()
        if len(parts) == 1:
            return parts[0]
        return f"{parts[0]} {parts[-1][0]}."

    def initials(self):
        letters = ""
        for part in self.name.split():
            letters += part[0].upper()
        return letters[0] + letters[-1] if len(letters) > 1 else letters

    def bank_summary(self):
        if not self.account_number:
            return ""
        return f"Account ending {self.account_number[-4:]}\nSort code {self.sort_code}"

    def save_payment_details(self, address, account_number, sort_code):
        self.address = address
        self.account_number = account_number
        self.sort_code = sort_code

    def save_profile(self, name, email, address, account_number, sort_code):
        self.name = name.strip()
        self.email = email.strip()
        self.save_payment_details(address.strip(), account_number, sort_code)


class UserStore:
    def __init__(self):
        self._users = {}

    def add(self, user):
        self._users[user.username.lower()] = user

    def find(self, username):
        return self._users.get(username.strip().lower())

    def log_in(self, username, password):
        user = self.find(username)
        if user and user.check_password(password):
            return user
        return None

    def register(self, username, password, confirm, name, email, address):
        username = username.strip()
        problem = registration_error(username, name, email, password, confirm)
        if problem is None and self.find(username):
            problem = f"The username {username} is taken. Try another."
        if problem:
            return None, problem
        user = User(username, password, name, email, address)
        self.add(user)
        return user, None

    def reset_password(self, username, password, confirm):
        user = self.find(username)
        if user is None:
            return "We can't find an account with that username."
        problem = password_error(password, confirm)
        if problem:
            return problem
        user.set_password(password)
        return None
