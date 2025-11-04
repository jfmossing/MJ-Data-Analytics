# -*- coding: utf-8 -*-
"""
Created on Sat Mar  6 17:22:28 2021

@author: Josh Mossing
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import report_util

# The class Career_Data takes in a csv file containing MJ's stats
# The columns utilzed in the data set are initialized by df.columnName

class Career_Data:
    def __init__ (self, data_set: str): 
        df = pd.read_csv(data_set, usecols=['EndYear', 'Win', 'FG_PCT', 'FT_PCT','PTS'])
        self.end_year = df.EndYear
        self.fg_pct = df.FG_PCT
        self.ft_pct = df.FT_PCT
        self.wins = df.Win
        self.points = df.PTS
        self.df = pd.read_csv(data_set, usecols=['EndYear', 'Win', 'FG_PCT', 'FT_PCT','PTS'])

#The function below computes the avg points over MJ's career
#The functions loops through all 1072 games and gathers the data into 2 lists
#The lists career_year and career_points are used in display_points_plot()
    def compute_career_avg_points(self):
        year_points = self.df[['EndYear','PTS']]
        current_year = 0
        global career_year
        global career_points
        career_year = []
        career_points = []
        
        for j in range(year_points.shape[0]):
            year = year_points['EndYear'][j]
            if year != current_year:
                count = 0
                total_points = 0
                for k in range(year_points.shape[0]):
                    if year_points['EndYear'][k] == year:
                        points = year_points['PTS'][k]
                        count = count+ 1 
                        total_points = total_points + points
                current_year = year
                career_year.append(year)
                career_points.append(total_points/count)
       
    def display_points_plot (self):
        plt.plot(career_year,career_points)
        plt.title('Michael Jordan AVG points per game over career')
        plt.xlabel('Year')
        plt.ylabel('AVG points per game')
        plt.grid()
        plt.xticks(np.arange(min(career_year), max(career_year)+1,2.0))
        plt.yticks(np.arange(20,40,2))
        plt.show()

#The function below computes the avg fg percentage over MJ's career
#The functions loops through all 1072 games and gathers the data into 2 lists
#The lists career_fg_year and career_fg_pct are used in display_fg_plot()
    def compute_career_avg_fg(self):
        year_fg = self.df[['EndYear','FG_PCT']]
        current_year = 0
        global career_fg_year
        global career_fg_pct
        career_fg_year = []
        career_fg_pct = []
        
        for j in range(year_fg.shape[0]):
            year = year_fg['EndYear'][j]
            if year != current_year:
                count = 0
                total_fg = 0
                for k in range(year_fg.shape[0]):
                    if year_fg['EndYear'][k] == year:
                        fg = year_fg['FG_PCT'][k]
                        count = count+ 1 
                        total_fg = total_fg + fg
                current_year = year
                career_fg_year.append(year)
                career_fg_pct.append(total_fg/count)
            
    def display_fg_plot (self):
        plt.plot(career_fg_year,career_fg_pct)
        plt.title('Michael Jordan FG PCT over career')
        plt.xlabel('Year')
        plt.ylabel('FG PCT')
        plt.grid()
        plt.xticks(np.arange(min(career_fg_year), max(career_fg_year)+1,2.0))
        plt.yticks(np.arange(0.4,0.6,0.025))
        plt.show()

# The five functions below will be included in the Introduction data table
# The total wins, total points, avg points, avg fg percentage, & avg ft percentage
    def compute_total_wins (self): 
        total_wins = self.wins.cumsum(axis=None)
        total_wins = total_wins.iloc[-1]
        return total_wins
      
    def compute_total_points (self):
       total_points = self.points.cumsum(axis=None)
       # print(total_points.value_counts())
       total_points = total_points.iloc[-1]
       return total_points
        
    def compute_average_points (self):
        average_points = int(self.points.mean())
        return average_points
    
    def compute_average_fg (self):
        average_fg = round((self.fg_pct.mean()),3)
        return average_fg
   
    def compute_average_ft (self):
        average_ft = round((self.ft_pct.mean()),3)
        return average_ft

#test_case is an instance of the Career_Data class and passes in the csv
test_case = Career_Data('michael-jordan-nba-career-regular-season-stats-by-game.csv')
test_case.compute_career_avg_points()
test_case.compute_career_avg_fg()

#Utilized report_util to output the report to HTML
report = report_util.Report('Michael Jordan career NBA stats')

#Section 1 of the report includes an introduction to the dataset and a table
section_1 = report.add_section('Introduction: Michael Jordan')
paragraph_1 = section_1.add_paragraph()
paragraph_1.append("Michael Jordan is an athlete that rarely needs an introduction.. he is one of the greatest of all time athletes. MJ, the 6 foot 6, #3 overall draft pick in 1984 landed in Chicago, Illinois. Some of his career highlights include 6x NBA Champion, 6x NBA Finals MVP, 5x NBA Most Valuable Player. The data that is generated in this report will shed some light on how MJ accomplished these incredible feats. The data will be outputted in a manner that will show the relationship between his statistics and time. Table 1 shows several career stats and later on into the report there are graphs showing MJ's performance over his career.")

#The five variables below are assigned to functions that are called
#These variables are used in table_1 below
total_wins = test_case.compute_total_wins()
total_points = test_case.compute_total_points()
avg_points_game = test_case.compute_average_points()
avg_fg = test_case.compute_average_fg()
avg_ft = test_case.compute_average_ft()

table_1 = section_1.add_table()
table_1.caption = 'Career stats'
column_names = ['Total wins', 'Total points', 'Avg points per game','Avg fg %', 'Avg ft %'] 
data = [[total_wins,total_points, avg_points_game, avg_fg, avg_ft]]
table_1.set_header(column_names)
table_1.set_data(data)

#Section 2 of the report includes a line graph and some takeaways from the graph
section_2 = report.add_section('Body: Performance over the years')
paragraph_2 = section_2.add_paragraph()
paragraph_2.append("Michael Jordan had the highest average points per game in 1987. And from 1995 to 2003 his average steadily decreased. For Figure 1 and Figure 2, it is interesting to add context that MJ won NBA Championships in 1991, 1992, 1993, 1996, 1997, and 1998.")
chart_1 = section_2.add_figure()
chart_1.caption = ('Line graph')
test_case.display_points_plot()

#Section 3 includes a line graph and also some takeaways
section_3 = report.add_section("Body: Performance over the years cont'd")
paragraph_3 = section_3.add_paragraph()
paragraph_3.append("Michael Jordan's highest fg percentage were from 1988-1991. Fairly consistant with Figure 1., some of his best years according to the stat books were from 1987-1991.")
chart_2 = section_3.add_figure()
chart_2.caption = ('Line graph')
test_case.display_fg_plot()

#Section 4 conclusion to the data report
section_4 = report.add_section("Conclusion")
paragraph_4 = section_4.add_paragraph()
paragraph_4.append("Michael Jordan is one of the greatest athletes of all time and there really isn't a conclusion to his story and his career. Hopefully you enjoyed the data report. Lastly, if you have not seen The ESPN series “The Last Dance”, go watch at your earliest convenience. The MJ documentary is incredible, here is the link to the trailer. https://www.youtube.com/watch?v=N9Z9JtNcCWY") 


#Below lines are used to generate the report
html_generator = report_util.HTMLReportContext("")
html_generator.generate(report, "Mossing_Report")
