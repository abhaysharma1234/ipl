import csv 
import matplotlib
matplotlib.use('TkAgg')
from matplotlib import pyplot as plt

deliveries_data = csv.DictReader(open("/home/abhay/Documents/python_virtual_env/ipl/required_data/deliveries.csv"))
matches_data = csv.DictReader(open("/home/abhay/Documents/python_virtual_env/ipl/required_data/matches.csv"))

def match_played_by_team(data):
    years = ['2008','2009','2010','2011','2012','2013','2014','2015','2016','2017']
    match_per_team_per_year = {'Sunrisers Hyderabad':[0]*(len(years)), 'Royal Challengers Bangalore':[0]*(len(years)), 'Mumbai Indians':[0]*(len(years)), 'Rising Pune Supergiant':[0]*(len(years)), 'Gujarat Lions':[0]*(len(years)), 'Kolkata Knight Riders':[0]*(len(years)), 'Kings XI Punjab':[0]*(len(years)), 'Delhi Daredevils':[0]*(len(years)), 'Chennai Super Kings':[0]*(len(years)), 'Rajasthan Royals':[0]*(len(years)), 'Deccan Chargers':[0]*(len(years)), 'Kochi Tuskers Kerala':[0]*(len(years)), 'Pune Warriors':[0]*(len(years)), 'Rising Pune Supergiants':[0]*(len(years))}
    for match in data:
        season = match["season"]
        team = match['team1']
        if (season in years):
            if (match["team1"] and match["team2"]) in match_per_team_per_year :
                index_year = years.index(season)
                match_per_team_per_year[match['team1']][index_year] += 1
                match_per_team_per_year[match['team2']][index_year] += 1

    total_teams = []
    total_match_per_years = []
    for team,match_count in match_per_team_per_year.items():
        total_teams.append(team)
        total_match_per_years.append(match_count)

    # X-axis positions for years
    x = list(range(len(years)))

    # Initialize bottom as zeros for stacking
    bottom = [0] * len(years)

    plt.figure(figsize=(14, 7))

    # Assign a color for each team (can be customized)
    colors = plt.cm.tab20.colors  # Use a colormap for up to 20 teams

    for i, (team, win_counts) in enumerate(zip(total_teams, total_match_per_years)):
        plt.bar(x, win_counts, bottom=bottom, label=team, color=colors[i % len(colors)])
        # Update bottom for next team
        bottom = [bottom[j] + win_counts[j] for j in range(len(years))]

    plt.xticks(x, years)
    plt.xlabel('Year')
    plt.ylabel('Number of Matches Played')
    plt.title('IPL Matches Played Per Team Per Year (2008–2017)')
    plt.legend(loc='upper left', bbox_to_anchor=(1, 1))
    plt.tight_layout()
    plt.show()

print(match_played_by_team(matches_data))