import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


class ftball_match_Analysis:

    def __init__(self):
        self.data=pd.read_csv("football-players-data.csv",header=0)
        self.font1={'family':'Verdana','color':'black','size':20}
        self.font2={'family':'Verdana','color':'red','size':15}
        self.font3={'family':'Verdana','color':'Green','size':15}


    def show_data(self):
        print(self.data.to_string)


    def Top_10_Goal_scorers(self):
        Top10_Goals=self.data.sort_values(by="goals", ascending=False).head(10)
        colors=['lightcoral', 'indianred', 'brown', 'firebrick', 'maroon',
          'darkred', 'red', 'salmon', 'tomato', 'coral']
        plt.bar(Top10_Goals["player_name"], Top10_Goals["goals"],color=colors)
        plt.xticks(rotation=45, fontsize=6)
        plt.title("Top 10 Goal Scorers",fontdict=self.font1)
        plt.xlabel("Player",fontdict=self.font3)
        plt.ylabel("Goals",fontdict=self.font2)
        plt.tight_layout()
        plt.show()

    def minutes_played_chart(self):
        Top_10played=self.data.sort_values(by="minutes_played",ascending=False).head(10)
        colors1 = ['forestgreen', 'limegreen', 'darkgreen', 'green', 'lime',
          'chartreuse', 'greenyellow', 'palegreen', 'lightgreen', 'springgreen']
        plt.figure(figsize=(12,6))
        plt.bar(Top_10played["player_name"],Top_10played["minutes_played"],color=colors1)
        plt.xticks(rotation=45, fontsize=6)
        plt.title("Top 10 minutes Played",fontdict=self.font1)
        plt.xlabel("Player",fontdict=self.font3)
        plt.ylabel("Minutes Played",fontdict=self.font2)
        plt.tight_layout()
        plt.show()
    
    def nationality_chart(self):
        Country_count = self.data["nationality"].value_counts()
        colors2 = ['lavender','thistle','plum','violet','orchid','mediumorchid','mediumpurple','blueviolet','darkviolet','indigo']
        plt.barh(Country_count.index,Country_count.values,edgecolor="black",color=colors2)
        plt.title("Nationality Wise comparison ",fontdict=self.font1)
        plt.xlabel("Number of Players")
        plt.ylabel("Country")
        plt.tight_layout()
        plt.show()


    def show_plots(self):
        analysis.Top_10_Goal_scorers()
        analysis.minutes_played_chart()
        analysis.nationality_chart()

        
analysis=ftball_match_Analysis()
analysis.show_plots()

