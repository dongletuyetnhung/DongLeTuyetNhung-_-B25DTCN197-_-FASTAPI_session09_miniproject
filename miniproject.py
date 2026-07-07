from fastapi import FastAPI,status,HTTPException
from pydantic import BaseModel,Field
from datetime import datetime
from fastapi.responses import JSONResponse

app = FastAPI()

tickets_db = [
    {"id": 1, "movie_name": "Doctor Strange 3", "room_code": "IMAX-01", "quantity": 2, "status": "confirmed", "created_at": "2026-07-01T19:00:00Z"},
    {"id": 2, "movie_name": "Avatar 3", "room_code": "PREMIUM-02", "quantity": 1, "status": "confirmed", "created_at": "2026-07-01T20:15:00Z"}
]

@app.get("/tickets")
def get_tickets() :
    return{
        "statusCode": 200,
        "message": "lấy danh sách vé thành công",
        "data": tickets_db,
        "error": None,
        "timestamp": datetime.now().isoformat(),
        "path": "/tickets"   
    }
class ticket(BaseModel) :
    movie_name: str = Field(...,min_length=1)
    room_code: str = Field(...,min_length=1)
    quantity: int = Field(...,ge=1, le=10)  
@app.post("/tickets")
def create_tickets(ticket: ticket) :
    for values in tickets_db :
        if values["room_code"] == ticket.room_code and values["movie_name"] == ticket.movie_name :
            raise HTTPException(
                status_code= status.HTTP_400_BAD_REQUEST,
                detail= "Lỗi: Vé xem phim tại phòng chiếu này đã được đặt!"
            )
            break
    new_tickets = ticket.model_dump()
    new_tickets["id"] = len(tickets_db) + 1
    tickets_db.append(new_tickets)
    return{
        "statusCode": 201,
        "message": "Đặt vé thành công!",
        "data": new_tickets,
        "error": None,
        "timestamp": datetime.now().isoformat(),
        "path": "/tickets"

    }
    
@app.delete("/tickets/{ticket_id}")
def delete_tickets(ticket_id:int) :
    for values in tickets_db: 
        if values["id"] == ticket_id :
            tickets_db.remove(values)
            return{
                "statusCode": 200,
                "message": "Hủy vé thành công!",
                "data": None,
                "error": None,
                "timestamp": datetime.now().isoformat(),
                "path": "/tickets/1"
            }
            break
    raise HTTPException(
        status_code= status.HTTP_404_NOT_FOUND,
        detail= "Lỗi: Không tìm thấy mã vé yêu cầu!"
    )
    
                
            
    
    
         
        
           
    
        