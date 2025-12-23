from minivenmo.wallets import MiniVenmoWallet, Activity, Feed


class User:
    def __init__(self, user_id: int, name: str, email: str):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.wallet = MiniVenmoWallet(user_id)
        self.feed = Feed(self, [])

    def pay(self, amount: float, recipient: 'User') -> dict:

        cash, credits = self.wallet.pay(amount)

        transaction = {
            'from': self.user_id,
            'to': recipient.user_id,
            'amount': amount
        }
        return transaction

    def retrieve_activity(self) -> list[str]:
        return [
            f"{activity.description} - {activity.amount} to {activity.to.name}" for activity in self.feed.activities
        ]


    def add_friend(self, friend: "User") -> None:
        try:
        except UserNotFoundError:
        pass
