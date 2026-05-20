# names of hurricanes
names = ['Cuba I', 'San Felipe II Okeechobee', 'Bahamas', 'Cuba II', 'CubaBrownsville', 'Tampico', 'Labor Day', 'New England', 'Carol', 'Janet', 'Carla', 'Hattie', 'Beulah', 'Camille', 'Edith', 'Anita', 'David', 'Allen', 'Gilbert', 'Hugo', 'Andrew', 'Mitch', 'Isabel', 'Ivan', 'Emily', 'Katrina', 'Rita', 'Wilma', 'Dean', 'Felix', 'Matthew', 'Irma', 'Maria', 'Michael']

# months of hurricanes
months = ['October', 'September', 'September', 'November', 'August', 'September', 'September', 'September', 'September', 'September', 'September', 'October', 'September', 'August', 'September', 'September', 'August', 'August', 'September', 'September', 'August', 'October', 'September', 'September', 'July', 'August', 'September', 'October', 'August', 'September', 'October', 'September', 'September', 'October']

# years of hurricanes
years = [1924, 1928, 1932, 1932, 1933, 1933, 1935, 1938, 1953, 1955, 1961, 1961, 1967, 1969, 1971, 1977, 1979, 1980, 1988, 1989, 1992, 1998, 2003, 2004, 2005, 2005, 2005, 2005, 2007, 2007, 2016, 2017, 2017, 2018]

# maximum sustained winds (mph) of hurricanes
max_sustained_winds = [165, 160, 160, 175, 160, 160, 185, 160, 160, 175, 175, 160, 160, 175, 160, 175, 175, 190, 185, 160, 175, 180, 165, 165, 160, 175, 180, 185, 175, 175, 165, 180, 175, 160]

# areas affected by each hurricane
areas_affected = [['Central America', 'Mexico', 'Cuba', 'Florida', 'The Bahamas'], ['Lesser Antilles', 'The Bahamas', 'United States East Coast', 'Atlantic Canada'], ['The Bahamas', 'Northeastern United States'], ['Lesser Antilles', 'Jamaica', 'Cayman Islands', 'Cuba', 'The Bahamas', 'Bermuda'], ['The Bahamas', 'Cuba', 'Florida', 'Texas', 'Tamaulipas'], ['Jamaica', 'Yucatn Peninsula'], ['The Bahamas', 'Florida', 'Georgia', 'The Carolinas', 'Virginia'], ['Southeastern United States', 'Northeastern United States', 'Southwestern Quebec'], ['Bermuda', 'New England', 'Atlantic Canada'], ['Lesser Antilles', 'Central America'], ['Texas', 'Louisiana', 'Midwestern United States'], ['Central America'], ['The Caribbean', 'Mexico', 'Texas'], ['Cuba', 'United States Gulf Coast'], ['The Caribbean', 'Central America', 'Mexico', 'United States Gulf Coast'], ['Mexico'], ['The Caribbean', 'United States East coast'], ['The Caribbean', 'Yucatn Peninsula', 'Mexico', 'South Texas'], ['Jamaica', 'Venezuela', 'Central America', 'Hispaniola', 'Mexico'], ['The Caribbean', 'United States East Coast'], ['The Bahamas', 'Florida', 'United States Gulf Coast'], ['Central America', 'Yucatn Peninsula', 'South Florida'], ['Greater Antilles', 'Bahamas', 'Eastern United States', 'Ontario'], ['The Caribbean', 'Venezuela', 'United States Gulf Coast'], ['Windward Islands', 'Jamaica', 'Mexico', 'Texas'], ['Bahamas', 'United States Gulf Coast'], ['Cuba', 'United States Gulf Coast'], ['Greater Antilles', 'Central America', 'Florida'], ['The Caribbean', 'Central America'], ['Nicaragua', 'Honduras'], ['Antilles', 'Venezuela', 'Colombia', 'United States East Coast', 'Atlantic Canada'], ['Cape Verde', 'The Caribbean', 'British Virgin Islands', 'U.S. Virgin Islands', 'Cuba', 'Florida'], ['Lesser Antilles', 'Virgin Islands', 'Puerto Rico', 'Dominican Republic', 'Turks and Caicos Islands'], ['Central America', 'United States Gulf Coast (especially Florida Panhandle)']]

# damages (USD($)) of hurricanes
damages = ['Damages not recorded', '100M', 'Damages not recorded', '40M', '27.9M', '5M', 'Damages not recorded', '306M', '2M', '65.8M', '326M', '60.3M', '208M', '1.42B', '25.4M', 'Damages not recorded', '1.54B', '1.24B', '7.1B', '10B', '26.5B', '6.2B', '5.37B', '23.3B', '1.01B', '125B', '12B', '29.4B', '1.76B', '720M', '15.1B', '64.8B', '91.6B', '25.1B']

# deaths for each hurricane
deaths = [90,4000,16,3103,179,184,408,682,5,1023,43,319,688,259,37,11,2068,269,318,107,65,19325,51,124,17,1836,125,87,45,133,603,138,3057,74]

# 1
# Update Recorded Damages
conversion = {"M": 1000000,
              "B": 1000000000}
def updated_damages(damages):
  updated_list = []
  for damage in damages:
    if damage == 'Damages not recorded':
      updated_list.append(damage)
    elif "M" in damage:
      clean_num = float(damage.strip("M"))
      updated_list.append(clean_num * conversion["M"])
    elif "B" in damage:
      clean_num = float(damage.strip("B"))
      updated_list.append(clean_num * conversion["B"])
  return updated_list
# test function by updating damages
damages_float = updated_damages(damages)
#print(damages_float)


# 2 
# Create a Table
def hurricane_data(names, months, years, max_sustained_winds, areas_affected, damages_float, deaths):
  hurricanes = {}
  for i in range(0, len(names)):
    hurricanes[names[i]] = {
      "Name": names[i],
      "Month": months[i],
      "Year": years[i],
      "Max Sustained Wind": max_sustained_winds[i],
      "Areas Affected": areas_affected[i],
      "Damage": damages_float[i],
      "Deaths": deaths[i]
    }
  return hurricanes

#testing function on the lists of data provided:
#print(hurricane_data(names, months, years, max_sustained_winds, areas_affected, damages_float, deaths))

# Create and view the hurricanes dictionary
# 3
# Organizing by Year
def hurricanes_year(hurricanes_dict):
  by_year_dict = {}
  for name in hurricanes_dict:
    current_cane = hurricanes_dict[name]
    current_year = current_cane["Year"]
    if current_year not in by_year_dict:
      by_year_dict[current_year] = [current_cane]
    else:
      by_year_dict[current_year].append(current_cane)
  return by_year_dict

# create a new dictionary of hurricanes with year and key
hurricanes_dict = hurricane_data(names, months, years, max_sustained_winds, areas_affected, damages_float, deaths)
#print(f"The hurricanes year is ,{hurricanes_year(hurricanes_dict)}")

# 4
# Counting Damaged Areas
# create dictionary of areas to store the number of hurricanes involved in
def affected_area(hurricanes_dict):
  area_dict = {}
  for name in hurricanes_dict:
    areas_list = hurricanes_dict[name]["Areas Affected"]
    for area in areas_list:
      if area not in area_dict:
        area_dict[area] = 1   
      else:
        area_dict[area] += 1   
  return area_dict
hurricanes_dict = hurricane_data(names, months, years, max_sustained_winds, areas_affected, damages_float, deaths)
#print(f"The number of affected area is,{affected_area(hurricanes_dict)}")

# 5 
# Calculating Maximum Hurricane Count
# find most frequently affected area and the number of hurricanes involved in
def area_affected_most(hurricanes_dict): 
  max_area = ""
  max_area_count = 0
  affected_areas_count = affected_area(hurricanes_dict)
  for area in affected_areas_count:
    current_area_count = affected_areas_count[area]
    if current_area_count > max_area_count:
      max_area = area
      max_area_count = current_area_count 
  return max_area , max_area_count
hurricanes_dict = hurricane_data(names, months, years, max_sustained_winds, areas_affected, damages_float, deaths)
most_hit_area, hit_count = area_affected_most(hurricanes_dict)
print(f"The area affected by the most hurricanes is {most_hit_area} with {hit_count} hits.")
  
# 6
# Calculating the Deadliest Hurricane
# find highest mortality hurricane and the number of deaths
def greatest_number_deaths(hurricanes_dict):
  max_mortality_hurricane = ""
  max_mortality_count = 0
  for hurricane in hurricanes_dict:
    number_of_deaths = hurricanes_dict[hurricane]["Deaths"]
    if max_mortality_count < number_of_deaths:
      max_mortality_count = number_of_deaths
      max_mortality_hurricane = hurricane
  return max_mortality_hurricane , max_mortality_count
hurricanes_dict = hurricane_data(names, months, years, max_sustained_winds, areas_affected, damages_float, deaths)
most_hit_area, hit_count = greatest_number_deaths(hurricanes_dict)
print(f"The deadliest hurricanes is {most_hit_area} with {hit_count} hits.")


# 7
# Rating Hurricanes by Mortality
# categorize hurricanes in new dictionary with mortality severity as key
def group_by_mortality(hurricanes_dict):
  hurricanes_by_mortality = {0: [], 1: [], 2: [], 3: [], 4: [], 5: []}
  for hurricane in hurricanes_dict:
    hurricane_data = hurricanes_dict[hurricane]
    deaths = hurricane_data["Deaths"]
    if deaths == 0:
      hurricanes_by_mortality[0].append(hurricane_data)
    elif deaths > 0 and deaths <= 100:
      hurricanes_by_mortality[1].append(hurricane_data)
    elif deaths > 100 and deaths <= 500:
      hurricanes_by_mortality[2].append(hurricane_data)
    elif deaths > 500 and deaths <= 1000:
      hurricanes_by_mortality[3].append(hurricane_data)
    elif deaths > 1000 and deaths <= 10000:
      hurricanes_by_mortality[4].append(hurricane_data)
    else:
      hurricanes_by_mortality[5].append(hurricane_data)
  return hurricanes_by_mortality
hurricanes_dict = hurricane_data(names, months, years, max_sustained_winds, areas_affected, damages_float, deaths)
group_by_mortality(hurricanes_dict)
rated_hurricanes = group_by_mortality(hurricanes_dict)
print(f"The ratings of hurricanes are {rated_hurricanes}")

# 8 Calculating Hurricane Maximum Damage
# find highest damage inducing hurricane and its total cost
def highest_damage_hurricane(hurricanes_dict):
  max_damage_hurricane = ""
  max_damage_cost = 0
  for hurricane in hurricanes_dict:
    hurricane_data = hurricanes_dict[hurricane]
    damage = hurricanes_dict[hurricane]["Damage"]
    if damage != "Damages not recorded" and damage >  max_damage_cost:
      max_damage_cost = damage
      max_damage_hurricane = hurricane
  return max_damage_hurricane, max_damage_cost
max_damage_hurricane,max_damage_cost = highest_damage_hurricane(hurricanes_dict)
hurricanes_dict = hurricane_data(names, months, years, max_sustained_winds, areas_affected, damages_float, deaths)
print(f"The highest damage inducing hurricane is {max_damage_hurricane} and the cost is {max_damage_cost}")

# 9
# Rating Hurricanes by Damage
damage_scale = {0: 0,
                1: 100000000,
                2: 1000000000,
                3: 10000000000,
                4: 50000000000}
  
# categorize hurricanes in new dictionary with damage severity as key
def rating_hurricanes_by_damage(hurricanes_dict):
  hurricanes_by_damage = {0:[],1:[],2:[],3:[],4:[],5:[]}
  for hurricane in hurricanes_dict:
    current_hurricane = hurricanes_dict[hurricane]
    damage = current_hurricane["Damage"]
    if damage == "Damages not recorded":
      hurricanes_by_damage[0].append(current_hurricane)
    elif isinstance(damage, (int, float)) and damage > 0 and damage <= 100000000:
      hurricanes_by_damage[1].append(current_hurricane)
    elif isinstance(damage, (int, float)) and damage > 100000000 and damage <= 1000000000:
      hurricanes_by_damage[2].append(current_hurricane)
    elif isinstance(damage, (int, float)) and damage > 1000000000 and damage <= 10000000000:
      hurricanes_by_damage[3].append(current_hurricane) 
    elif isinstance(damage, (int, float)) and damage > 50000000000:
      hurricanes_by_damage[5].append(current_hurricane)
    else:
      hurricanes_by_damage[4].append(current_hurricane)
  return hurricanes_by_damage

rating_hurricanes_by_damage = rating_hurricanes_by_damage(hurricanes_dict)
hurricanes_dict = hurricane_data(names, months, years, max_sustained_winds, areas_affected, damages_float, deaths) 
print(f"Rating of hurricanes by the cost of damage is {rating_hurricanes_by_damage}")   


    
    

    

