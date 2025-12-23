"""minivenmo module."""

from minivenmo.users import User

class MiniVenmo:

    def create_user(self, name: str, email: str) -> dict:
        pass

    def get_user(self, user_id: int) -> dict:
        pass

class MiniVenmoWallet:

    def __init__(self, user: User):
        self.user_id = user_id
        self._credit = 0
        self._balance = 0

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, amount: float):
        self._balance = amount

    @property
    def credit(self) -> float:
        return self._credit

    @credit.setter
    def credit(self, amount: float):
        self._credit = amount

    def pay(self, amount) -> tuple[float, float]:
        if self.balance >= amount:
            self.balance -= amount
        else:
            remaining = amount - self.balance
            self.credit -= remaining
            self.balance = 0

        return self.balance, self.credit

    def render_feed(self) -> list[str]:
        feed = self.user
        print(

class Feed:

    def __init__(self, user: User, activities: list["Activity"]):
        self.user = user
        self.activities = activities

    def add_activity(self, activity: "Activity") -> None:
        # TODO: Save this to sqlite
        self.activities.append(activity)

class Activity:

    def __init__(self, description: str, to: User, amount: float) -> None:
        self.description = description
        self.to = to
        self.amount = amount
