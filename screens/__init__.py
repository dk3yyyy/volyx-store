"""Imports all screen classes used by the store."""
from screens.account import LoginScreen, PasswordResetScreen, ProfileScreen, RegisterScreen
from screens.checkout import BasketScreen, CheckoutScreen, OrderDetailsScreen, OrderPlacedScreen
from screens.shop import HomeScreen, ProductScreen, SearchResultsScreen, WriteReviewScreen

ALL_SCREENS = [
    LoginScreen, RegisterScreen, PasswordResetScreen, ProfileScreen,
    HomeScreen, SearchResultsScreen, ProductScreen, WriteReviewScreen,
    BasketScreen, CheckoutScreen, OrderPlacedScreen, OrderDetailsScreen,
]
