# cdswakemaya

Keeps Maya (https://fatumaimktg.streamlit.app/) awake on Streamlit Community Cloud.

A GitHub Action runs every 6 hours, opens Maya in a headless browser, and clicks
"Yes, get this app back up!" if the app is asleep. Streamlit sleeps apps after
12 hours without traffic.

Run it by hand before a demo: Actions → Keep Maya awake → Run workflow.
