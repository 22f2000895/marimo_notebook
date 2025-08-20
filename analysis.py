# email: 22f2000895@ds.study.iitm.ac.in
# This notebook demonstrates reactive programming with Marimo.
# Changes to a cell, such as a widget's value, automatically
# update all cells that depend on it.

import marimo as mo
import pandas as pd
import numpy as np
import altair as alt

# Cell 1: Data Generation and Preparation
# This cell creates a sample dataset. It serves as the
# initial data source for all subsequent analysis cells.
# No dependencies here, this is the root of our data flow.
@mo.cell
def data_setup():
    df = pd.DataFrame({
        "sepal_length": np.random.normal(5.8, 0.5, 150),
        "sepal_width": np.random.normal(3.0, 0.3, 150),
        "petal_length": np.random.normal(4.3, 0.8, 150),
        "species": np.random.choice(
            ["setosa", "versicolor", "virginica"], 150
        ),
    })
    mo.md(
        "### Dataset Overview\n\n"
        f"This dataset contains {len(df)} randomly generated entries."
    )
    return df,

# Cell 2: Interactive Widget
# This cell creates a slider widget that allows the user to
# set a minimum value for sepal length. This cell is a
# source of interactivity and is a dependency for the next cell.
@mo.cell
def sepal_length_slider():
    min_sepal_length = mo.ui.slider(
        label="Minimum Sepal Length (cm)",
        start=4.0,
        stop=7.0,
        step=0.1,
        value=5.0,
    )
    return min_sepal_length,

# Cell 3: Dynamic Data Filtering and Plotting
# This cell depends on the 'df' from Cell 1 and the
# 'min_sepal_length' from Cell 2.
# When the slider value changes, this cell will automatically
# re-execute, filtering the data and redrawing the plot.
@mo.cell
def filtered_data(df, sepal_length_slider):
    filtered_df = df[df["sepal_length"] >= sepal_length_slider.value]
    
    chart = alt.Chart(filtered_df).mark_point().encode(
        x="sepal_width",
        y="sepal_length",
        color="species",
        tooltip=["sepal_width", "sepal_length", "species"],
    ).properties(
        title=f"Sepal Dimensions (Filtered: min length >= {sepal_length_slider.value} cm)"
    ).interactive()
    
    return filtered_df, chart,

# Cell 4: Dynamic Markdown Output
# This cell depends on the 'filtered_df' from Cell 3.
# As the slider updates and Cell 3 re-executes, this cell
# will also re-execute, displaying the new count of rows.
@mo.cell
def filtered_data_summary(filtered_df):
    num_rows = len(filtered_df)
    mo.md(
        f"**Filtered Data Summary:**\n\n"
        f"After applying the filter, the dataset now contains **{num_rows}** entries."
    )
    return

# Cell 5: Displaying the Plot
# This cell depends on 'chart' from Cell 3.
# It simply renders the Altair chart.
@mo.cell
def display_chart(chart):
    return mo.ui.altair_chart(chart),
