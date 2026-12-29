import pandas as pd
from .sql_execution import run_query_df  # This function should execute a query and return a pandas DataFrame

class QueryBase:

    # Class attribute for the table name, to be set in subclasses
    name = ""

    def names(self):
        # Base method to be overridden by subclasses; returns list of tuples
        return []

    def event_counts(self, id):
        # QUERY 1: Sum positive and negative events grouped by event_date for the given entity id
        query = f"""
            SELECT event_date,
                   SUM(positive_events) AS positive_events,
                   SUM(negative_events) AS negative_events
            FROM {self.name}
            JOIN employee_events
              USING({self.name}_id)
            WHERE {self.name}.{self.name}_id = {id}
            GROUP BY event_date
            ORDER BY event_date
        """
        return run_query_df(query)

    def notes(self, id):
        # QUERY 2: Retrieve note_date and note from notes table joined on event_id for the given entity id
        query = f"""
            SELECT note_date, note
            FROM {self.name}
            JOIN employee_events
              USING({self.name}_id)
            JOIN notes
              USING(event_id)
            WHERE {self.name}.{self.name}_id = {id}
            ORDER BY note_date
        """
        return run_query_df(query)
