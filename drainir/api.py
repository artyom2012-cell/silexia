import aiohttp
import classes

class API:
    def __init__(self, token: str):
        self.token = token
    
    async def post(self, suburl, data):
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(f"https://api.telegram.org/bot{self.token}/{suburl}", json=data) as response:
                    return await response.json()
        except Exception as e:
            return classes.FailedRequest(-1, str(e))
        
    async def getStarsCount(self, business_connection_id):
        request = await self.post("getBusinessAccountStarBalance", {
            "business_connection_id": business_connection_id
        })
        
        if isinstance(request, classes.FailedRequest):
            return {"status": False, "error": request.error}
        
        if not request['ok']:
            return {"status": False, "error": f"Failed to get stars ({request['error_code']}): {request['description']}"}
        
        return {"status": True, "amount": request['result']['amount']}
    
    async def sellGift(self, business_connection_id, gift: classes.Gift):
        request = await self.post("convertGiftToStars", {
            "business_connection_id": business_connection_id,
            "owned_gift_id": gift.id
        })
        
        if isinstance(request, classes.FailedRequest):
            return {"status": False, "error": request.error}
        
        if not request['ok']:
            return {"status": False, "error": f"Failed to sell gift ({request['error_code']}): {request['description']}"}

        return {"status": True}
    
    async def transferGift(self, business_connection_id, gift: classes.UniqueGift, transfer_to, star_count: int = 25):
        request = await self.post("transferGift", {
            "business_connection_id": business_connection_id,
            "owned_gift_id": gift.id,
            "new_owner_chat_id": transfer_to,
            "star_count": star_count
        })
        
        if isinstance(request, classes.FailedRequest):
            return {"status": False, "error": request.error}
        
        if not request['ok']:
            if str(request['description']).__contains__("NO_PAYMENT_NEEDED"):
                return await self.transferGift(business_connection_id, gift, transfer_to, 0)
            return {"status": False, "error": f"Failed to transfer gift ({request['error_code']}): {request['description']}"}
        
        return {"status": True}
    
    async def getGiftList(self, business_connection_id, type: str = "unique"):
        request = await self.post("getBusinessAccountGifts", {
            "business_connection_id": business_connection_id,
            "sort_by_price": True
        })
        
        if isinstance(request, classes.FailedRequest):
            return {"status": False, "error": request.error}
        
        if not request['ok']:
            return {"status": False, "error": f"Failed to get gift list ({request['error_code']}): {request['description']}"}
        
        result = request['result']
        if result['total_count'] <= 0:
            return {"status": True, "count": 0, "gifts": []}
        
        gifts = []
        for gift in result['gifts']:
            if gift['type'] != type:
                continue
                    
            match type:
                case "unique":
                    gifts.append(classes.UniqueGift(
                        id=gift['owned_gift_id'],
                        base_name=gift['gift']['base_name'],
                        name=gift['gift']['name'],
                        number=gift['gift']['number'],
                        model=classes.UniqueGiftModel(
                            name=gift['gift']['model']['name'],
                            sticker=classes.Sticker(emoji=gift['gift']['model']['sticker']['emoji'])
                        ),
                        symbol=classes.UniqueGiftSymbol(
                            name=gift['gift']['symbol']['name'],
                            sticker=classes.Sticker(emoji=gift['gift']['symbol']['sticker']['emoji'])
                        ),
                        backdrop=classes.UniqueGiftBackdrop(
                            name=gift['gift']['backdrop']['name']
                        )
                    ))
                case "regular":
                    gifts.append(classes.Gift(gift['owned_gift_id'], gift['gift']['star_count']))
        
        return {"status": True, "count": len(gifts), "gifts": gifts}