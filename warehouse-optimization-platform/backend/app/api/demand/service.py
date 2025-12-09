import csv
import io
from app.core.database import db

class DemandService:

    @staticmethod
    async def process_csv(file):
        # Read & decode CSV
        content = await file.read()
        decoded = content.decode("utf-8")

        csv_reader = csv.DictReader(io.StringIO(decoded))

        products = []
        demands = []

        # STEP 1: Validate and collect data
        for row in csv_reader:
            if "productId" not in row or "productName" not in row or "demand" not in row:
                raise Exception("CSV missing required fields")

            demand_value = int(row["demand"])
            demands.append(demand_value)

            products.append({
                "productId": row["productId"],
                "name": row["productName"],
                "demand": demand_value
            })

        # STEP 2: Compute demand thresholds
        max_demand = max(demands)
        min_demand = min(demands)
        high_threshold = max_demand * 0.66
        low_threshold  = max_demand * 0.33

        classified_products = []

        # STEP 3: Classify every product
        for p in products:
            demand = p["demand"]
            normalized = (demand - min_demand) / (max_demand - min_demand)

            if demand >= high_threshold:
                demand_class = "high"
            elif demand >= low_threshold:
                demand_class = "medium"
            else:
                demand_class = "low"

            classified_products.append({
                "productId": p["productId"],
                "name": p["name"],
                "demand": demand,
                "frequency": float(normalized),
                "demandClass": demand_class
            })

        # STEP 4: Save data to MongoDB (replace old demand)
        db["products"].delete_many({})
        db["products"].insert_many(classified_products)

        # STEP 5: Return stats
        return {
            "totalProducts": len(classified_products),
            "highDemand": sum(p["demandClass"] == "high" for p in classified_products),
            "mediumDemand": sum(p["demandClass"] == "medium" for p in classified_products),
            "lowDemand": sum(p["demandClass"] == "low" for p in classified_products)
        }
