# Imports from employee_events package
from employee_events.employee import Employee
from employee_events.team import Team
from employee_events.query_base import QueryBase
from employee_events.sql_execution import *

# Imports from report utilities and components
from report.utils import load_model
from report.base_components.base_component import BaseComponent, Dropdown, Radio, MatplotlibViz, DataTable
from report.combined_components.combined_component import CombinedComponent, FormGroup

# UI and plotting imports
from fasthtml.common import H1, Div, App
import matplotlib.pyplot as plt


# Header component showing model name
class Header(BaseComponent):
    def build_component(self, entity_id=None, model=None):
        return H1(model.name)


# Dropdown to select employee or team
class ReportDropdown(Dropdown):
    def build_component(self, entity_id=None, model=None):
        self.label = model.name
        return super().build_component(entity_id, model)

    def component_data(self, entity_id=None, model=None):
        return model.names()


# Line chart visualization using event counts
class LineChart(MatplotlibViz):
    def visualization(self, entity_id=None, model=None):
        df = model.event_counts(entity_id)
        df = df.fillna(0).set_index("event_date").sort_index()
        df = df.cumsum()
        df.columns = ["Positive", "Negative"]

        fig, ax = plt.subplots()
        df.plot(ax=ax)
        self.set_axis_styling(ax, border_color="black", font_color="black")
        ax.set_title("Cumulative Events Over Time")
        ax.set_xlabel("Day")
        ax.set_ylabel("Event Count")
        return fig


# Bar chart visualization using model predictions
class BarChart(MatplotlibViz):
    predictor = load_model()

    def visualization(self, entity_id=None, model=None):
        data = model.model_data(entity_id)
        proba = self.predictor.predict_proba(data)[:, 1]

        pred = proba.mean() if model.name == "team" else proba[0]

        fig, ax = plt.subplots()
        ax.barh([''], [pred])
        ax.set_xlim(0, 1)
        ax.set_title('Predicted Recruitment Risk', fontsize=20)
        self.set_axis_styling(ax, border_color="black", font_color="black")
        return fig


# Combine visualizations into a grid layout
class Visualizations(CombinedComponent):
    children = [LineChart(), BarChart()]
    outer_div_type = Div(cls='grid')


# DataTable showing notes related to the entity
class NotesTable(DataTable):
    def component_data(self, entity_id=None, model=None):
        return model.notes(entity_id)


# Form with radio buttons and dropdown for filters
class DashboardFilters(FormGroup):
    id = "top-filters"
    action = "/update_data"
    method = "POST"
    children = [
        Radio(values=["Employee", "Team"], name='profile_type', hx_get='/update_dropdown', hx_target='#selector'),
        ReportDropdown(id="selector", name="user-selection"),
    ]


# Full dashboard report page combining components
class Report(CombinedComponent):
    children = [
        Header(),
        DashboardFilters(),
        Visualizations(),
        NotesTable()
    ]


# Initialize FastHTML app and report instance
app = App()
report = Report()


# Root route showing employee with ID 1
@app.get('/')
def index():
    return report(1, Employee())


# Employee report route by ID
@app.get('/employee/{id}')
def employee_report(id: str):
    return report(id, Employee())


# Team report route by ID
@app.get('/team/{id}')
def team_report(id: str):
    return report(id, Team())


# Dropdown update route on profile type change
@app.get('/update_dropdown{r}')
def update_dropdown(r):
    dropdown = DashboardFilters.children[1]
    profile_type = r.query_params.get('profile_type')
    if profile_type == 'Team':
        return dropdown(None, Team())
    elif profile_type == 'Employee':
        return dropdown(None, Employee())


# Update data route handling POST form submission
@app.post('/update_data')
async def update_data(r):
    from fasthtml.common import RedirectResponse
    data = await r.form()
    profile_type = data._dict['profile_type']
    id = data._dict['user-selection']
    if profile_type == 'Employee':
        return RedirectResponse(f"/employee/{id}", status_code=303)
    elif profile_type == 'Team':
        return RedirectResponse(f"/team/{id}", status_code=303)


# Start serving the app
app.serve()
