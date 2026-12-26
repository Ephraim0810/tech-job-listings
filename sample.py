"""Illustrative data only. Compare medians within each pay period."""
import pandas as pd

jobs = pd.DataFrame(dict(job_id=[1,2,3,4], remote=[True,False,True,False]))
pay = pd.DataFrame(dict(job_id=[4,2,3,1], lower=[24,60000,30,78000],
                        upper=[30,80000,36,95000], period=["hour","year","hour","year"]))
rows = jobs.merge(pay, on="job_id", validate="one_to_one")
rows["midpoint"] = (rows.lower + rows.upper) / 2
print(rows.groupby(["period","remote"]).midpoint.median())
