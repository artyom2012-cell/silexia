class FailedRequest:
    def __init__(self, code: int = 0, error: str = ""):
        self.code = code
        self.error = error

class Sticker:
    def __init__(self, emoji: str = ""):
        self.emoji = emoji

class Gift:
    def __init__(self, id: str = "", star_count: int = 0):
        self.id = id
        self.star_count = star_count

class UniqueGiftModel:
    def __init__(self, name: str = "", sticker: Sticker = None):
        self.name = name
        self.sticker = sticker

class UniqueGiftSymbol:
    def __init__(self, name: str = "", sticker: Sticker = None):
        self.name = name
        self.sticker = sticker

class StarAmount:
    def __init__(self, amount: int = 0):
        self.amount = amount

class UniqueGiftBackdrop:
    def __init__(self, name: str = ""):
        self.name = name

class UniqueGift:
    def __init__(self, id: int = 0, base_name: str = "", name: str = "", number: int = 0,
                 model: UniqueGiftModel = None, symbol: UniqueGiftSymbol = None, 
                 backdrop: UniqueGiftBackdrop = None, transfer_price: int = 0):
        self.id = id
        self.base_name = base_name
        self.name = name
        self.number = number
        self.model = model
        self.symbol = symbol
        self.backdrop = backdrop
        self.transfer_price = transfer_price

class Gifts:
    def __init__(self, gifts: list[Gift] = None):
        self.gifts = gifts if gifts is not None else []

class User:
    def __init__(self, id: int = 0, first_name: str = "", last_name: str = "",
                 username: str = "", language_code: str = ""):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.language_code = language_code

class Chat:
    def __init__(self, id: int = 0, type: str = "", title: str = "", username: str = "",
                 first_name: str = "", last_name: str = "", is_forum: bool = False):
        self.id = id
        self.type = type
        self.title = title
        self.username = username
        self.first_name = first_name
        self.last_name = last_name
        self.is_forum = is_forum