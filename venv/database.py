from motor.motor_asyncio import AsyncIOMotorClient

client = AsyncIOMotorClient("mongodb://localhost:27017")

db = client["icms"]

agents = db["agents"]
cases = db["cases"]
reports = db["reports"]