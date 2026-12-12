from datetime import datetime

class VehicleBookingService:
    def __init__(self):
        self.bookings = []
        self.next_id = 1001

    def create_booking(self, employee_name, vehicle_plate, hours, rate_per_hour=75000):
        total_cost = hours * rate_per_hour
        record = {
            "booking_id": f"BK-{self.next_id}",
            "employee_name": employee_name,
            "vehicle_plate": vehicle_plate,
            "hours": hours,
            "total_cost": total_cost,
            "status": "Pending",
            "created_at": datetime.now().isoformat()
        }
        self.bookings.append(record)
        self.next_id += 1
        return record

    def approve_booking(self, booking_id):
        for item in self.bookings:
            if item["booking_id"] == booking_id:
                item["status"] = "Approved"
                return item
        return None

    def get_active_bookings(self):
        return [b for b in self.bookings if b["status"] != "Cancelled"]
