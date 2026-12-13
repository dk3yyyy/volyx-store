"""Log in, registration, password reset and profile screens."""
from pywebio.output import put_button, put_scope, put_widget, toast
from pywebio.pin import pin, put_input
from pywebio.session import run_js

from accounts import profile_error
import components as ui
import templates as tpl
from models import digits_only, money, nice_date
from screens.base import Screen
from styles import INK


class LoginScreen(Screen):
    name = "login"
    needs_login = False
    show_nav = False

    def render(self, notice=""):
        ui.login_auth_page(
            title="Log in",
            intro="Welcome back. Log in to search, shop and check out.",
            notice=notice,
            username=put_input("username", label="Username", value=self.app.last_username),
            password=put_input("password", type="password", label="Password"),
            submit=put_button("Log in", onclick=self.log_in, color="primary"),
            links=[put_button("Forgot password?", onclick=self.forgot_password, link_style=True),
                   put_button("Register", onclick=lambda: self.app.go("register"), link_style=True),
                   put_button("Fill demo details", onclick=self.fill_demo, link_style=True)],
            hint="Try the demo account: username user, password user1234.")
        ui.submit_on_enter(".auth")
        run_js("""
            const input = document.querySelector('.login-password input');
            if (input) input.setAttribute('autocomplete', 'current-password');
            window.volyxTogglePassword = function(button) {
                const box = button.parentElement.querySelector('input');
                if (!box) return;
                const showing = box.type === 'password';
                box.type = showing ? 'text' : 'password';
                button.textContent = showing ? 'Hide' : 'Show';
                button.setAttribute('aria-label', showing ? 'Hide password' : 'Show password');
                box.focus();
            };
        """)

    def fill_demo(self):
        pin.username = "user"
        pin.password = "user1234"
        self.clear_error()
        toast("Demo login details filled in. Select Log in to continue.", duration=3)

    def log_in(self):
        username = pin.username or ""
        self.app.last_username = username
        user = self.app.users.log_in(username, pin.password or "")
        if user is None:
            self.show_error("That username and password don't match. Check both and try again.")
            return
        self.app.log_in(user, welcome=f"Welcome back, {user.first_name()}.")

    def forgot_password(self):
        self.app.last_username = pin.username or ""
        self.app.go("reset")


class RegisterScreen(Screen):
    name = "register"
    needs_login = False
    show_nav = False

    def render(self):
        ui.auth_page(
            title="Create an account",
            intro="You'll need an account to check out and write reviews.",
            fields=[put_input("reg_name", label="Full name", placeholder="Josh Victor"),
                    put_input("reg_email", label="Email", placeholder="ada@example.com"),
                    put_input("reg_address", label="Address", placeholder="12 Grey Street, Newcastle, NE1 6AE"),
                    put_input("reg_username", label="Username", placeholder="Letters, numbers and _"),
                    put_input("reg_password", type="password", label="Password", placeholder="At least 8 characters"),
                    put_input("reg_confirm", type="password", label="Confirm password")],
            submit=put_button("Create account", onclick=self.register, color="primary"),
            links=[put_button("I already have an account", onclick=lambda: self.app.go("login"), link_style=True)])
        ui.submit_on_enter(".auth")

    def register(self):
        user, problem = self.app.users.register(
            username=pin.reg_username or "", password=pin.reg_password or "", confirm=pin.reg_confirm or "",
            name=pin.reg_name or "", email=pin.reg_email or "", address=pin.reg_address or "")
        if problem:
            self.show_error(problem)
            return
        self.app.log_in(user, welcome=f"Welcome to Volyx, {user.first_name()}.")


class PasswordResetScreen(Screen):
    name = "reset"
    needs_login = False
    show_nav = False

    def render(self):
        ui.auth_page(
            title="Password reset",
            intro="Choose a new password for your account.",
            fields=[put_input("reset_username", label="Username", value=self.app.last_username),
                    put_input("new_password", type="password", label="New password", placeholder="At least 8 characters"),
                    put_input("confirm_password", type="password", label="Confirm password")],
            submit=put_button("Reset password", onclick=self.reset, color="primary"),
            links=[put_button("Back to log in", onclick=lambda: self.app.go("login"), link_style=True)],
            hint="A real shop would email you a reset link first. This demo lets you reset it straight away.")
        ui.submit_on_enter(".auth")

    def reset(self):
        username = pin.reset_username or ""
        problem = self.app.users.reset_password(username, pin.new_password or "", pin.confirm_password or "")
        if problem:
            self.show_error(problem)
            return
        self.app.last_username = username
        self.app.go("login", notice="Password updated. Log in with your new password.")


class ProfileScreen(Screen):
    name = "profile"
    nav_tab = "profile"

    def __init__(self, app):
        super().__init__(app)
        self.editing = False

    def render(self):
        user = self.app.user
        if self.editing:
            put_widget(tpl.PROFILE_EDIT, {
                "initials": user.initials(), "username": user.username,
                "fields": [
                    put_input("profile_name", label="Full name", value=user.name),
                    put_input("profile_email", label="Email", value=user.email),
                    put_input("profile_address", label="Address", value=user.address),
                    put_input("profile_account_number", label="Account number", value=user.account_number,
                              placeholder="8 digits"),
                    put_input("profile_sort_code", label="Sort code", value=user.sort_code,
                              placeholder="6 digits, e.g. 12-34-56"),
                ],
                "error": [put_scope("form_error")],
                "actions": [
                    put_button("Cancel", onclick=self.cancel_edit, color="light"),
                    put_button("Save changes", onclick=self.save_profile, color="primary"),
                ],
            })
            return

        orders = []
        for order in reversed(user.orders):
            orders.append({"number": [put_button(order.number,
                                                   onclick=lambda number=order.number: self.app.go(
                                                       "order_details", order_number=number),
                                                   link_style=True)],
                           "placed": nice_date(order.placed, with_year=True),
                           "items": ui.plural(order.item_count, "item"), "total": money(order.total)})

        put_widget(tpl.PROFILE, {
            "initials": user.initials(), "username": user.username, "name": user.name, "email": user.email,
            "address": user.address or "Not saved yet",
            "bank": user.bank_summary() or "Not saved yet. They're saved when you place an order.",
            "orders": orders,
            "actions": [
                put_button("Edit profile", onclick=self.start_edit, color="light"),
                put_button("Log out", onclick=self.app.log_out, color="dark"),
            ],
        })

    def start_edit(self):
        self.editing = True
        self.app.redraw()

    def cancel_edit(self):
        self.editing = False
        self.app.redraw()

    def save_profile(self):
        name = pin.profile_name or ""
        email = pin.profile_email or ""
        address = pin.profile_address or ""
        account_number = pin.profile_account_number or ""
        sort_code = pin.profile_sort_code or ""

        problem = profile_error(name, email, account_number, sort_code)
        if problem:
            self.show_error(problem)
            return

        account_digits = digits_only(account_number)
        sort_digits = digits_only(sort_code)
        formatted_sort_code = (
            f"{sort_digits[:2]}-{sort_digits[2:4]}-{sort_digits[4:]}" if sort_digits else ""
        )
        self.app.user.save_profile(name, email, address, account_digits, formatted_sort_code)
        self.editing = False
        self.app.redraw()
        toast("Profile updated.", color=INK)
