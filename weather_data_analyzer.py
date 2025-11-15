# Weather Data Analyzer
# You are a meteorologist analyzing historical weather data. The data is provided as a list of tuples, where each tuple contains the ('YYYY-MM-DD', max_temp_celsius, min_temp_celsius, precipitation_mm). Your job is to write a Python script to analyze this weather data.

# You must implement the following functions:

# get_daily_temp_swing(weather_day_tuple):
# Input: A single weather tuple (date, max_t, min_t, precip).
# Output: The difference between the max and min temperature for that day.

def get_daily_temp_swing(weather_day_tuple):
     date, max_t, min_t, precip = weather_day_tuple
     return max_t - min_t


# find_day_with_largest_swing(weather_data):
# Input: The main list of weather data.
# Output: The date string ('YYYY-MM-DD') of the day with the largest temperature swing. If there’s a tie, return the date that occurs earliest in the list.

def find_day_with_largest_swing(weather_data):
    largest_swing = -1
    best_date = ""

    for day in weather_data:
        swing = day[1] - day[2]

        if swing > largest_swing:
            largest_swing = swing
            best_date = day[0]

    return best_date


# count_days_above_precip(weather_data, threshold):
# Input: The weather data list and a numerical threshold.
# Output: The number of days where precipitation was strictly greater than the threshold.


def  count_days_above_precip(weather_data, threshold):
    data_list = []
    threshold = []
    caunt = 0

    for day in weather_data:
        precipitation = day[3]

        if precipitation > threshold:
            caunt = caunt + 1

    return caunt

# get_monthly_summary(weather_data):
# Input: The weather data list.
# Logic: Find all unique months (e.g., '2023-10'). For each month, calculate the average maximum temperature and the total precipitation.
# Output: A list of tuples ('YYYY-MM', avg_max_temp, total_precip). This list must be sorted by month.

def get_monthly_summary(weather_data):
    
    
    months = []

    for day in weather_data:
        date = day[0]         
        month = date[0:7]   
        max_temp = day[1]
        precip = day[3] 

    monthly_summary = []
  
    months.sort() 

    for i in months:
        month_str = i[0]
        total_max = i[1]
        days_count = i[2]
        total_precip = i[3]

        avg_max = total_max / days_count  
    monthly_summary.append((month_str, avg_max, total_precip))

    return monthly_summary


def analyze_weather(weather_data):
    day_largest_swing = find_day_with_largest_swing(weather_data)
    days_heavy_rain = count_days_above_precip(weather_data,)
    summary = get_monthly_summary(weather_data)

    final_result = (day_largest_swing, days_heavy_rain, summary)
    return final_result

weather_data = [
    ('2023-10-01', 22, 10, 5.5),   # Swing: 12
    ('2023-10-02', 25, 11, 0.0),   # Swing: 14
    ('2023-10-03', 24, 15, 12.0),  # Swing: 9
    ('2023-11-01', 18, 7, 2.5),    # Swing: 11
    ('2023-11-02', 15, 6, 15.5),   # Swing: 9
    ('2023-11-03', 16, 9, 8.0)    # Swing: 7
]

print(analyze_weather(weather_data))