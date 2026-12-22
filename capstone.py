import numpy as np
import streamlit as st
import pandas as pd
st.write("""
# COVID-19 Across Different Countries, 2020-2023: Comparing Daily Changes and Cumulative Reported Cases

**Created by Aisha Oyediran**

Explore historical COVID-19 case counts from the Johns Hopkins
University CSSE dataset. Select countries to compare their reported
cases over time, and switch between cumulative totals and daily
changes in reported cases.
""")

st.write("""
## How to navigate this app

1. Choose cumulative totals or daily changes.
2. Enter the number of countries you want to compare.
3. Enter each country name with the first letter capitalized

Each line represents one country. Daily counts are calculated by subtracting the previous day's cumulative total.

## About the data
Source: Johns Hopkins University CSSE COVID-19 dataset.

These are historical reported counts. JHU stopped collecting and reporting global COVID-19 data in March 2023.
Countries differ in their testing and reporting practices.

[View the source data](https://github.com/CSSEGISandData/COVID-19/tree/master/csse_covid_19_data/csse_covid_19_time_series)
""")
url = "https://raw.githubusercontent.com/CSSEGISandData/COVID-19/refs/heads/master/csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_confirmed_global.csv"
covid = pd.read_csv(url)

exclude = [
    'Antarctica',
    'Diamond Princess',
    'MS Zaandam',
    'Summer Olympics 2020',
    'Winter Olympics 2022'
]

for name in exclude:
    covid = covid.loc[covid['Country/Region'] != name]

country_cases = covid.drop(['Province/State', 'Lat', 'Long'], axis = 1)
country_cases = country_cases.groupby(['Country/Region']).sum().reset_index()

display = st.radio(
    "Choose case counts",
    ("Cumulative", "Daily")
)
number = st.number_input("Number of countries to compare", value = 2)
if st.checkbox("Show available country names"):
    st.write(country_cases['Country/Region'])

chart_data = {}
if number < 1:
    st.write("Enter at least one country.")
else:
    for i in range(number):
        country = st.text_input("Country " + str(i + 1) + " (match capitalization)")
        if country:
            selected_country = country_cases.loc[country_cases['Country/Region'] == country]
            if len(selected_country) == 0:
                st.write("Country not found: " + country)
            else:
                counts = selected_country.drop(['Country/Region'], axis = 1).unstack()
                counts = np.asarray(counts)
                if display == "Daily":
                    counts = counts[1 : counts.size] - counts[0 : (counts.size - 1)]
                chart_data[country] = counts
if len(chart_data) > 0:
    st.write(display + " reported cases")
    if display == "Daily":
        st.write("X-axis: Days since January 23, 2020")
        st.write("Y-axis: Daily change in reported COVID-19 cases")
        st.write("Daily counts are changes in cumulative totals. Decreases appear as negative values.")
    else:
        st.write("X-axis: Days since January 22, 2020")
        st.write("Y-axis: Cumulative reported COVID-19 cases")

    st.line_chart(pd.DataFrame(chart_data))