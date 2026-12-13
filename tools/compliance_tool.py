
import sqlite3
from config import DATABASE_PATH


class ComplianceTool:

    def inspect_calling_policy(self):

        connection = sqlite3.connect(DATABASE_PATH)
        connection.row_factory = sqlite3.Row

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT id, allowed_until, source, mandatory FROM call_rules"
            )

            rules = [dict(row) for row in cursor.fetchall()]

            return {
                "ok": True,
                "rule_count": len(rules),
                "rules": rules
            }

        except sqlite3.Error as error:
            return {
                "ok": False,
                "error": str(error)
            }

        finally:
            connection.close()


compliance_tool = ComplianceTool()
