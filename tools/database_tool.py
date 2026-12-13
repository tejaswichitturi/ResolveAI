
import sqlite3
from config import DATABASE_PATH


class DatabaseTool:

    def __init__(self):
        self.database_path = str(DATABASE_PATH)

    def investigate_collection_discrepancy(self):
        """
        Investigate the difference between the source collection
        records and the dashboard's paid-only total.
        """

        try:
            connection = sqlite3.connect(self.database_path)
            connection.row_factory = sqlite3.Row

            # Read all collection records.
            records = connection.execute("""
                SELECT id, agent, amount, payment_status
                FROM collection_records
                ORDER BY id
            """).fetchall()

            if not records:
                connection.close()
                return {
                    "ok": False,
                    "error": "No collection records found."
                }

            # Calculate totals from actual database records.
            total_amount = sum(float(row["amount"]) for row in records)

            paid_records = [
                row for row in records
                if row["payment_status"].lower() == "paid"
            ]

            dashboard_total = sum(
                float(row["amount"]) for row in paid_records
            )

            excluded_records = [
                row for row in records
                if row["payment_status"].lower() != "paid"
            ]

            excluded_total = sum(
                float(row["amount"]) for row in excluded_records
            )

            # Group records by payment status.
            status_summary = connection.execute("""
                SELECT
                    payment_status,
                    COUNT(*) AS record_count,
                    SUM(amount) AS total_amount
                FROM collection_records
                GROUP BY payment_status
            """).fetchall()

            connection.close()

            return {
                "ok": True,
                "investigation": "collection_dashboard_discrepancy",
                "evidence": {
                    "total_source_amount": total_amount,
                    "dashboard_paid_total": dashboard_total,
                    "excluded_amount": excluded_total,
                    "total_records": len(records),
                    "paid_records": len(paid_records),
                    "excluded_records": len(excluded_records),
                    "status_breakdown": [
                        {
                            "status": row["payment_status"],
                            "count": row["record_count"],
                            "amount": float(row["total_amount"] or 0)
                        }
                        for row in status_summary
                    ],
                    "excluded_record_details": [
                        {
                            "id": row["id"],
                            "agent": row["agent"],
                            "amount": float(row["amount"]),
                            "status": row["payment_status"]
                        }
                        for row in excluded_records
                    ]
                },
                "finding": (
                    "The dashboard counts only records with payment_status "
                    "'paid'. Records with other statuses are excluded."
                ),
                "recommendation": (
                    "Confirm the intended business definition of collected "
                    "amount before changing dashboard calculation logic."
                )
            }

        except sqlite3.Error as error:
            return {
                "ok": False,
                "error": f"Database investigation failed: {error}"
            }


database_tool = DatabaseTool()
