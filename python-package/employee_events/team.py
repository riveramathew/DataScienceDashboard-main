# Import the QueryBase class
from .query_base import QueryBase

# Import dependencies for sql execution
from .sql_execution import run_query, run_query_df

class Team(QueryBase):

    # Set the class attribute `name` to the string "team"
    name = "team"

    def names(self):
        """
        Query 5: Returns a list of tuples with team names and their IDs.
        """
        query = f"""
            SELECT team_name, team_id
            FROM {self.name}
        """
        return run_query(query)

    def username(self, id):
        """
        Query 6: Returns a list of tuples with the team name
        matching the provided team ID.
        """
        query = f"""
            SELECT team_name
            FROM {self.name}
            WHERE team_id = {id}
        """
        return run_query(query)

    def model_data(self, id):
        """
        Returns a pandas DataFrame with positive and negative event totals
        for all employees in the team with the given team ID.
        """
        query = f"""
            SELECT positive_events, negative_events FROM (
                SELECT employee_id,
                       SUM(positive_events) AS positive_events,
                       SUM(negative_events) AS negative_events
                FROM {self.name}
                JOIN employee_events
                  USING({self.name}_id)
                WHERE {self.name}.{self.name}_id = {id}
                GROUP BY employee_id
            )
        """
        return run_query_df(query)