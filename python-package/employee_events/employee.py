# Import the QueryBase class
from .query_base import QueryBase

# Import dependencies needed for sql execution
from .sql_execution import run_query, run_query_df

class Employee(QueryBase):

    # Set the class attribute `name` to the string "employee"
    name = "employee"

    def names(self):
        """
        Query 3: Returns a list of tuples with employee full names and their IDs.
        """
        query = f"""
            SELECT full_name, employee_id
            FROM {self.name}
        """
        return run_query(query)

    def username(self, id):
        """
        Query 4: Returns a list of tuples with the full name of the employee 
        matching the provided employee ID.
        """
        query = f"""
            SELECT full_name
            FROM {self.name}
            WHERE employee_id = {id}
        """
        return run_query(query)

    def model_data(self, id):
        """
        Returns a pandas DataFrame with the sum of positive and negative events
        for the specified employee ID.
        """
        query = f"""
            SELECT SUM(positive_events) AS positive_events,
                   SUM(negative_events) AS negative_events
            FROM {self.name}
            JOIN employee_events
              USING({self.name}_id)
            WHERE {self.name}.{self.name}_id = {id}
        """
        return run_query_df(query)