
import sqlite3
from datetime import datetime, timezone
from uuid import uuid4

from config import DATABASE_PATH


class ConflictTool:

    def create_conflict(
        self,
        request_id,
        topic,
        statement_a,
        statement_b
    ):

        connection = sqlite3.connect(DATABASE_PATH)

        try:
            conflict_id = uuid4().hex[:8]

            connection.execute(
                """
                INSERT INTO conflicts (
                    id, request_id, topic,
                    statement_a, statement_b,
                    status, created_at
                )
                VALUES (?, ?, ?, ?, ?, 'pending', ?)
                """,
                (
                    conflict_id,
                    request_id,
                    topic,
                    statement_a,
                    statement_b,
                    datetime.now(timezone.utc).isoformat()
                )
            )

            connection.commit()

            return {
                "ok": True,
                "conflict_id": conflict_id,
                "status": "pending"
            }

        except sqlite3.Error as error:
            connection.rollback()

            return {
                "ok": False,
                "error": str(error)
            }

        finally:
            connection.close()

    def get_conflict(self, conflict_id):

        connection = sqlite3.connect(DATABASE_PATH)
        connection.row_factory = sqlite3.Row

        try:
            row = connection.execute(
                "SELECT * FROM conflicts WHERE id = ?",
                (conflict_id,)
            ).fetchone()

            if not row:
                return {
                    "ok": False,
                    "error": "Conflict not found."
                }

            return {
                "ok": True,
                "conflict": dict(row)
            }

        finally:
            connection.close()


conflict_tool = ConflictTool()
