from fastapi import APIRouter

router = APIRouter()


@router.post("/transfer")
async def transfer_money(data: dict):

    sender = data.get("sender")

    receiver = data.get("receiver")

    amount = data.get("amount")

    return {
        "status": "SUCCESS",
        "sender": sender,
        "receiver": receiver,
        "amount": amount,
        "message": "Money transferred successfully"
    }


@router.post("/schedule")
async def schedule_transfer(data: dict):

    return {
        "status": "SUCCESS",
        "message": "Transfer scheduled successfully",
        "data": data
    }