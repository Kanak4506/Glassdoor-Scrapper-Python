
import glassdoor_scraper as gs
import pandas as pd

df = gs.getJobs("data scientist", 35, True, 15)

df.to_csv("glassdoor_jobs.csv", index=False)
