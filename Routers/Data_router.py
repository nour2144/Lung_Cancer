from fastapi import APIRouter, Request

router = APIRouter(
    prefix = "/data",
    tags = ["Data"],
)
@router.post("/send_user")
async def send_user(request = Request):
    print(request.app.feature)
    return {"status":'good'}

@router.get("/search")
def search(request: Request):

    name = request.query_params.get("name")
    age = request.query_params.get("age")
    return {
        "name": name,
        "age": age
    }